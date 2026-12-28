"""Coordinator notification reconciliation and retry regression tests.

The tests compile the production notification methods against controlled
Home Assistant notification and Store fakes. This exercises their actual
failure/retry behavior without starting a full Home Assistant instance.
"""
import ast
import asyncio
import hashlib
import json
import sys
import types
from copy import deepcopy
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[1]
PACKAGE = ROOT / "custom_components" / "home_assistant_health_manager"


class FakeLock:
    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc, tb):
        return False


class FakeStore:
    def __init__(self, error=None):
        self.error = error
        self.saved = []

    async def async_save(self, value):
        if self.error:
            error, self.error = self.error, None
            raise error
        self.saved.append(deepcopy(value))


class FakeNotifications:
    def __init__(self, create_error=None, dismiss_error=None):
        self.create_error = create_error
        self.dismiss_error = dismiss_error
        self.created = []
        self.dismissed = []

    def async_create(self, hass, message, *, title, notification_id):
        if self.create_error:
            error, self.create_error = self.create_error, None
            raise error
        self.created.append({
            "message": message,
            "title": title,
            "notification_id": notification_id,
        })

    def async_dismiss(self, hass, notification_id):
        if self.dismiss_error:
            error, self.dismiss_error = self.dismiss_error, None
            raise error
        self.dismissed.append(notification_id)


def _load_methods(monkeypatch):
    source = (PACKAGE / "coordinator.py").read_text(encoding="utf-8")
    tree = ast.parse(source)
    coordinator = next(
        node for node in tree.body
        if isinstance(node, ast.ClassDef) and node.name == "HealthManagerCoordinator"
    )
    names = {
        "async_notify_classification_reviews",
        "async_notify_unavailable_investigations",
    }
    methods = [
        node for node in coordinator.body
        if isinstance(node, ast.AsyncFunctionDef) and node.name in names
    ]
    assert {method.name for method in methods} == names

    notifications = FakeNotifications()
    ha = types.ModuleType("homeassistant")
    components = types.ModuleType("homeassistant.components")
    components.persistent_notification = notifications
    ha.components = components
    monkeypatch.setitem(sys.modules, "homeassistant", ha)
    monkeypatch.setitem(sys.modules, "homeassistant.components", components)

    entity_module = types.ModuleType(
        "notification_reconciliation_test.entity_classifications"
    )
    entity_module.get_review_due_entities = lambda data: list(
        data.get("due_entities", [])
    )
    package_module = types.ModuleType("notification_reconciliation_test")
    package_module.__path__ = [str(PACKAGE)]
    monkeypatch.setitem(sys.modules, package_module.__name__, package_module)
    monkeypatch.setitem(sys.modules, entity_module.__name__, entity_module)

    namespace = {
        "__package__": "notification_reconciliation_test",
        "DOMAIN": "home_assistant_health_manager",
        "deepcopy": deepcopy,
        "hashlib": hashlib,
        "json": json,
        "datetime": datetime,
        "timedelta": timedelta,
        "timezone": timezone,
        "find_current_investigation": _find_current_investigation,
    }
    exec(
        compile(ast.Module(body=methods, type_ignores=[]),
                str(PACKAGE / "coordinator.py"), "exec"),
        namespace,
    )
    coordinator_type = type(
        "NotificationCoordinator",
        (),
        {name: namespace[name] for name in names},
    )
    return coordinator_type, notifications


def _find_current_investigation(records, group_id):
    matches = [
        record for record in records.values()
        if record.get("group_id") == group_id
    ]
    return matches[-1] if matches else None


def _coordinator(monkeypatch, *, classification_options=None,
                 availability_options=None, classification_data=None,
                 availability_data=None):
    coordinator_type, notifications = _load_methods(monkeypatch)
    coordinator = coordinator_type()
    coordinator.hass = object()
    coordinator.entry = types.SimpleNamespace(options={
        "classification_review_notifications": True,
        **(classification_options or {}),
        **(availability_options or {}),
    })
    coordinator._state_lock = FakeLock()
    coordinator.classification_store = FakeStore()
    coordinator.availability_store = FakeStore()
    coordinator.entity_classifications = classification_data or {
        "due_entities": ["sensor.one"],
        "last_review_notification_fingerprint": "sensor.one",
    }
    coordinator.availability_data = availability_data or {
        "investigations": {},
        "last_notification_fingerprint": "previous",
        "last_notification_at": datetime.now(timezone.utc).isoformat(),
    }
    coordinator._classification_notification_reconcile_pending = True
    coordinator._availability_notification_reconcile_pending = True
    return coordinator, notifications


def _group():
    return {
        "group_id": "device:one",
        "title": "One device",
        "entity_ids": ["sensor.one"],
        "evidence": ["Repeated unavailable observations"],
        "earliest_unavailable_since": "2026-12-01T00:00:00+00:00",
        "latest_entity_returned_at": None,
        "source_domains": ["mqtt"],
    }


def test_classification_startup_recreates_matching_fingerprint_once(monkeypatch):
    coordinator, notifications = _coordinator(monkeypatch)
    asyncio.run(coordinator.async_notify_classification_reviews())
    assert len(notifications.created) == 1
    assert notifications.created[0]["notification_id"].endswith(
        "_classification_review_due"
    )
    assert coordinator._classification_notification_reconcile_pending is False
    assert coordinator.classification_store.saved[-1][
        "last_review_notification_fingerprint"
    ] == "sensor.one"

    asyncio.run(coordinator.async_notify_classification_reviews())
    assert len(notifications.created) == 1


def test_classification_creation_failure_keeps_reconciliation_pending(monkeypatch):
    coordinator, notifications = _coordinator(monkeypatch)
    notifications.create_error = RuntimeError("notification service failed")
    with pytest.raises(RuntimeError, match="notification service failed"):
        asyncio.run(coordinator.async_notify_classification_reviews())
    assert coordinator._classification_notification_reconcile_pending is True
    assert coordinator.classification_store.saved == []

    asyncio.run(coordinator.async_notify_classification_reviews())
    assert len(notifications.created) == 1
    assert coordinator._classification_notification_reconcile_pending is False


def test_classification_store_failure_retries_with_stable_notification_id(monkeypatch):
    coordinator, notifications = _coordinator(monkeypatch)
    coordinator.classification_store.error = OSError("store unavailable")
    with pytest.raises(OSError, match="store unavailable"):
        asyncio.run(coordinator.async_notify_classification_reviews())
    assert len(notifications.created) == 1
    assert coordinator._classification_notification_reconcile_pending is True
    assert coordinator.entity_classifications[
        "last_review_notification_fingerprint"
    ] == "sensor.one"

    asyncio.run(coordinator.async_notify_classification_reviews())
    assert len(notifications.created) == 2
    assert notifications.created[0]["notification_id"] == notifications.created[1]["notification_id"]
    assert coordinator._classification_notification_reconcile_pending is False


def test_availability_startup_recreates_matching_fingerprint_once(monkeypatch):
    coordinator, notifications = _coordinator(monkeypatch)
    coordinator.availability_data["investigations"] = {}
    group = _group()
    asyncio.run(coordinator.async_notify_unavailable_investigations([group]))
    assert len(notifications.created) == 1
    assert notifications.created[0]["notification_id"].endswith(
        "_unavailable_investigations_due"
    )
    assert coordinator._availability_notification_reconcile_pending is False

    asyncio.run(coordinator.async_notify_unavailable_investigations([group]))
    assert len(notifications.created) == 1


def test_availability_creation_failure_keeps_reconciliation_pending(monkeypatch):
    coordinator, notifications = _coordinator(monkeypatch)
    notifications.create_error = RuntimeError("notification service failed")
    with pytest.raises(RuntimeError, match="notification service failed"):
        asyncio.run(coordinator.async_notify_unavailable_investigations([_group()]))
    assert coordinator._availability_notification_reconcile_pending is True
    assert coordinator.availability_store.saved == []

    asyncio.run(coordinator.async_notify_unavailable_investigations([_group()]))
    assert len(notifications.created) == 1
    assert coordinator._availability_notification_reconcile_pending is False


def test_availability_store_failure_retries_with_stable_notification_id(monkeypatch):
    coordinator, notifications = _coordinator(monkeypatch)
    coordinator.availability_store.error = OSError("store unavailable")
    with pytest.raises(OSError, match="store unavailable"):
        asyncio.run(coordinator.async_notify_unavailable_investigations([_group()]))
    assert len(notifications.created) == 1
    assert coordinator._availability_notification_reconcile_pending is True
    # Failed persistence leaves the in-memory copy unchanged; the update
    # was prepared on a deep copy and is published only after Store succeeds.
    assert coordinator.availability_data["last_notification_fingerprint"] == "previous"

    asyncio.run(coordinator.async_notify_unavailable_investigations([_group()]))
    assert len(notifications.created) == 2
    assert notifications.created[0]["notification_id"] == notifications.created[1]["notification_id"]
    assert coordinator._availability_notification_reconcile_pending is False


def test_notification_paths_reconcile_independently(monkeypatch):
    coordinator, notifications = _coordinator(monkeypatch)
    notifications.create_error = RuntimeError("first notification fails")
    with pytest.raises(RuntimeError):
        asyncio.run(coordinator.async_notify_classification_reviews())
    assert coordinator._classification_notification_reconcile_pending is True

    # A failed classification notification does not mutate the independent
    # availability flag; its own retry succeeds and clears only that flag.
    asyncio.run(coordinator.async_notify_unavailable_investigations([_group()]))
    assert coordinator._availability_notification_reconcile_pending is False
    assert coordinator._classification_notification_reconcile_pending is True


def test_disabled_classification_notification_dismissal_clears_pending(monkeypatch):
    coordinator, notifications = _coordinator(
        monkeypatch, classification_options={"classification_review_notifications": False}
    )
    asyncio.run(coordinator.async_notify_classification_reviews())
    assert notifications.dismissed == [
        "home_assistant_health_manager_classification_review_due"
    ]
    assert coordinator._classification_notification_reconcile_pending is False


def test_disabled_availability_notification_dismissal_clears_pending(monkeypatch):
    coordinator, notifications = _coordinator(
        monkeypatch, availability_options={"unavailable_investigation_notifications": False}
    )
    asyncio.run(coordinator.async_notify_unavailable_investigations([_group()]))
    assert notifications.dismissed == [
        "home_assistant_health_manager_unavailable_investigations_due"
    ]
    assert coordinator._availability_notification_reconcile_pending is False
