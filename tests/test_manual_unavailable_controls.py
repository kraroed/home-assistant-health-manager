"""Regression tests for the manual unavailable-investigation action boundary.

The coordinator methods are compiled from their production AST nodes so these
tests exercise the real validation and persistence ordering without importing
Home Assistant's full runtime.
"""
import ast
from contextlib import contextmanager
import asyncio
import hashlib
import importlib
import importlib.util
import sys
import types
from copy import deepcopy
from datetime import datetime, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[1]
PACKAGE_PATH = ROOT / "custom_components" / "home_assistant_health_manager"


class FakeCoordinatorEntity:
    def __init__(self, coordinator):
        self.coordinator = coordinator
        self.hass = coordinator.hass


class FakeTextEntity:
    pass


class FakeButtonEntity:
    pass


class FakeState:
    def __init__(self, state):
        self.state = state


class FakeStates:
    def __init__(self, values):
        self.values = values

    def get(self, entity_id):
        return self.values.get(entity_id)


class FakeStore:
    def __init__(self, error=None):
        self.saved = []
        self.error = error

    async def async_save(self, value):
        if self.error:
            raise self.error
        self.saved.append(deepcopy(value))


class AsyncLock:
    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc, tb):
        return False


@contextmanager
def _load_platform_modules(monkeypatch):
    package_name = "manual_unavailable_test"
    package = types.ModuleType(package_name)
    package.__path__ = [str(PACKAGE_PATH)]
    monkeypatch.setitem(sys.modules, package_name, package)

    const = types.ModuleType(f"{package_name}.const")
    const.DOMAIN = "home_assistant_health_manager"
    monkeypatch.setitem(sys.modules, const.__name__, const)

    ha = types.ModuleType("homeassistant")
    components = types.ModuleType("homeassistant.components")
    text = types.ModuleType("homeassistant.components.text")
    text.TextEntity = FakeTextEntity
    button = types.ModuleType("homeassistant.components.button")
    button.ButtonEntity = FakeButtonEntity
    helpers = types.ModuleType("homeassistant.helpers")
    entity_registry = types.ModuleType("homeassistant.helpers.entity_registry")
    helpers.entity_registry = entity_registry
    update_coordinator = types.ModuleType("homeassistant.helpers.update_coordinator")
    update_coordinator.CoordinatorEntity = FakeCoordinatorEntity
    for name, module in (
        ("homeassistant", ha),
        ("homeassistant.components", components),
        ("homeassistant.components.text", text),
        ("homeassistant.components.button", button),
        ("homeassistant.helpers", helpers),
        ("homeassistant.helpers.entity_registry", entity_registry),
        ("homeassistant.helpers.update_coordinator", update_coordinator),
    ):
        monkeypatch.setitem(sys.modules, name, module)

    text_module = importlib.import_module(f"{package_name}.text")
    button_module = importlib.import_module(f"{package_name}.button")
    yield text_module, button_module
    for name in list(sys.modules):
        if name == package_name or name.startswith(f"{package_name}."):
            sys.modules.pop(name, None)


def _coordinator_class():
    source = (PACKAGE_PATH / "coordinator.py").read_text(encoding="utf-8")
    tree = ast.parse(source)
    coordinator_node = next(
        node for node in tree.body
        if isinstance(node, ast.ClassDef) and node.name == "HealthManagerCoordinator"
    )
    wanted = {
        "async_start_manual_unavailable_investigation",
        "_async_create_unavailable_investigation",
    }
    methods = [
        node for node in coordinator_node.body
        if isinstance(node, ast.AsyncFunctionDef) and node.name in wanted
    ]
    assert {node.name for node in methods} == wanted

    availability_path = PACKAGE_PATH / "availability_investigations.py"
    spec = importlib.util.spec_from_file_location(
        "manual_unavailable_test_availability", availability_path
    )
    availability = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(availability)

    namespace = {
        "hashlib": hashlib,
        "deepcopy": deepcopy,
        "datetime": datetime,
        "timezone": timezone,
        "start_unavailable_investigation": availability.start_investigation,
        "normalize_availability_data": lambda value: value,
    }
    compiled = compile(
        ast.Module(body=methods, type_ignores=[]),
        str(PACKAGE_PATH / "coordinator.py"),
        "exec",
    )
    exec(compiled, namespace)
    return type(
        "ManualInvestigationCoordinator",
        (),
        {name: namespace[name] for name in wanted},
    )


class FakeEntry:
    entry_id = "test-entry"


@pytest.fixture
def harness(monkeypatch):
    with _load_platform_modules(monkeypatch) as (text_module, button_module):
        coordinator_type = _coordinator_class()
    state_map = {"sensor.test": FakeState("unavailable")}
    coordinator = coordinator_type()
    coordinator.hass = types.SimpleNamespace(states=FakeStates(state_map))
    coordinator.availability_data = {"investigations": {}, "events": []}
    coordinator.availability_store = FakeStore()
    coordinator._state_lock = AsyncLock()
    coordinator.selected_manual_unavailable_entity_id = None
    coordinator.selected_unavailable_investigation_id = None
    coordinator.listener_updates = 0
    coordinator.refreshes = 0

    def update_listeners():
        coordinator.listener_updates += 1

    async def request_refresh():
        coordinator.refreshes += 1

    coordinator.async_update_listeners = update_listeners
    coordinator.async_request_refresh = request_refresh

    text_entity = text_module.UnavailableInvestigationEntityText(coordinator, FakeEntry())
    button_entity = button_module.StartManualUnavailableInvestigationButton(
        coordinator, FakeEntry()
    )
    return coordinator, state_map, text_entity, button_entity


def test_manual_text_control_accepts_only_currently_unavailable_entities(harness):
    coordinator, state_map, text_entity, _ = harness

    asyncio.run(text_entity.async_set_value("sensor.test"))
    assert coordinator.selected_manual_unavailable_entity_id == "sensor.test"

    state_map["sensor.test"] = FakeState("available")
    with pytest.raises(ValueError, match="currently unavailable"):
        asyncio.run(text_entity.async_set_value("sensor.test"))

    assert coordinator.selected_manual_unavailable_entity_id == "sensor.test"


def test_manual_button_rechecks_state_after_text_entry(harness):
    coordinator, state_map, text_entity, button_entity = harness

    asyncio.run(text_entity.async_set_value("sensor.test"))
    state_map["sensor.test"] = FakeState("available")

    with pytest.raises(ValueError, match="not currently unavailable"):
        asyncio.run(button_entity.async_press())

    assert coordinator.availability_data == {"investigations": {}, "events": []}
    assert coordinator.availability_store.saved == []
    assert coordinator.selected_unavailable_investigation_id is None
    assert coordinator.listener_updates == 1  # text selection only
    assert coordinator.refreshes == 0


def test_manual_investigation_store_failure_does_not_publish_partial_state(harness):
    coordinator, _, text_entity, button_entity = harness
    asyncio.run(text_entity.async_set_value("sensor.test"))
    coordinator.availability_store.error = OSError("simulated storage failure")

    with pytest.raises(OSError, match="simulated storage failure"):
        asyncio.run(button_entity.async_press())

    assert coordinator.availability_data == {"investigations": {}, "events": []}
    assert coordinator.selected_unavailable_investigation_id is None
    assert coordinator.listener_updates == 1  # text selection only
    assert coordinator.refreshes == 0


def test_manual_investigation_commits_record_and_event_after_store_save(harness):
    coordinator, _, text_entity, button_entity = harness
    asyncio.run(text_entity.async_set_value("sensor.test"))

    asyncio.run(button_entity.async_press())

    assert len(coordinator.availability_store.saved) == 1
    assert coordinator.availability_data["events"][-1]["action"] == "investigation_started"
    assert coordinator.availability_data["events"][-1]["entity_ids"] == ["sensor.test"]
    assert len(coordinator.availability_data["investigations"]) == 1
    record = next(iter(coordinator.availability_data["investigations"].values()))
    assert record["status"] == "investigating"
    assert record["cause_confirmed"] is False
    assert coordinator.selected_unavailable_investigation_id == record["investigation_id"]
    assert coordinator.listener_updates == 2  # text selection plus committed action
    assert coordinator.refreshes == 1
