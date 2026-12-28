"""Behavioral tests for the entity-classification action button."""

import asyncio
import importlib
import sys
import types
from pathlib import Path

import pytest


PACKAGE_PATH = (
    Path(__file__).parents[1]
    / "custom_components"
    / "home_assistant_health_manager"
)


class FakeCoordinatorEntity:
    def __init__(self, coordinator):
        self.coordinator = coordinator


class FakeButtonEntity:
    pass


@pytest.fixture
def button_module(monkeypatch):
    """Load button.py with minimal Home Assistant platform stubs."""
    package_name = "health_manager_button_test"
    package = types.ModuleType(package_name)
    package.__path__ = [str(PACKAGE_PATH)]
    monkeypatch.setitem(sys.modules, package_name, package)

    const = types.ModuleType(f"{package_name}.const")
    const.DOMAIN = "home_assistant_health_manager"
    monkeypatch.setitem(sys.modules, const.__name__, const)

    ha = types.ModuleType("homeassistant")
    components = types.ModuleType("homeassistant.components")
    button = types.ModuleType("homeassistant.components.button")
    button.ButtonEntity = FakeButtonEntity
    helpers = types.ModuleType("homeassistant.helpers")
    update_coordinator = types.ModuleType("homeassistant.helpers.update_coordinator")
    update_coordinator.CoordinatorEntity = FakeCoordinatorEntity

    for name, module in (
        ("homeassistant", ha),
        ("homeassistant.components", components),
        ("homeassistant.components.button", button),
        ("homeassistant.helpers", helpers),
        ("homeassistant.helpers.update_coordinator", update_coordinator),
    ):
        monkeypatch.setitem(sys.modules, name, module)

    module = importlib.import_module(f"{package_name}.button")
    try:
        yield module
    finally:
        for name in list(sys.modules):
            if name == package_name or name.startswith(f"{package_name}."):
                sys.modules.pop(name, None)


class FakeEntry:
    entry_id = "entry"


class FakeCoordinator:
    def __init__(self, entity_ids):
        self.selected_entity_classification_ids = entity_ids
        self.selected_entity_classification_id = entity_ids[0]
        self.selected_entity_classification = "expected"
        self.selected_entity_classification_reason = "Intentionally disabled."
        self.single_updates = []
        self.bulk_updates = []

    async def async_set_entity_classification(self, entity_id, classification, reason):
        self.single_updates.append((entity_id, classification, reason))

    async def async_set_entity_classifications(self, entity_ids, classification, reason):
        self.bulk_updates.append((entity_ids, classification, reason))


def test_apply_button_uses_single_entity_path_for_existing_record(button_module):
    coordinator = FakeCoordinator(["sensor.already_classified"])
    button = button_module.ApplyEntityClassificationButton(coordinator, FakeEntry())

    asyncio.run(button.async_press())

    assert coordinator.single_updates == [
        ("sensor.already_classified", "expected", "Intentionally disabled.")
    ]
    assert coordinator.bulk_updates == []


def test_apply_button_keeps_multi_entity_operation_on_protected_bulk_path(button_module):
    entity_ids = ["sensor.new_one", "binary_sensor.new_two"]
    coordinator = FakeCoordinator(entity_ids)
    button = button_module.ApplyEntityClassificationButton(coordinator, FakeEntry())

    asyncio.run(button.async_press())

    assert coordinator.single_updates == []
    assert coordinator.bulk_updates == [
        (entity_ids, "expected", "Intentionally disabled.")
    ]


def test_remove_button_clears_stale_bulk_selection(button_module):
    coordinator = FakeCoordinator(["sensor.old_one", "sensor.old_two"])
    coordinator.removed = []
    coordinator.listener_updates = 0

    async def remove(entity_id):
        coordinator.removed.append(entity_id)

    def update_listeners():
        coordinator.listener_updates += 1

    coordinator.async_remove_entity_classification = remove
    coordinator.async_update_listeners = update_listeners
    button = button_module.RemoveEntityClassificationButton(coordinator, FakeEntry())

    asyncio.run(button.async_press())

    assert coordinator.removed == ["sensor.old_one"]
    assert coordinator.selected_entity_classification_ids == []
    assert coordinator.selected_entity_classification_id is None
    assert coordinator.listener_updates == 1
