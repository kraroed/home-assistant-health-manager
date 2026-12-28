from homeassistant.components.sensor import SensorEntity, SensorStateClass
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .availability_storage import (
    EVENT_LIST_LIMIT as AVAILABILITY_EVENT_LIST_LIMIT,
    MAX_EVENTS as AVAILABILITY_STORAGE_EVENT_LIMIT,
)
from .investigation_history import build_selected_investigation
from .recorder_sizing import (
    RecordTooLargeError,
    pack_json_records,
    recorder_safe_attributes,
)

SENSORS = [
    ("status", "Health Status", None, None),
    ("health_overview", "Health Overview", None, None),
    ("unavailable_details", "Unavailable Details", None, None),
    ("unknown_details", "Unknown Details", None, None),
    ("integration_details", "Integration Details", None, None),
    ("investigation_details", "Investigation Details", None, None),
    ("diagnostic_details", "Diagnostic Details", None, None),
    ("report_verification", "Diagnostic Report Verification", None, None),
    *[(f"repair_plan_page_{page}", f"Repair Plan Page {page}", "items", SensorStateClass.MEASUREMENT) for page in range(1, 11)],
    ("active_issues", "Active Issues", "issues", SensorStateClass.MEASUREMENT),
    ("unavailable_entity_count", "Unavailable Entities", "entities", SensorStateClass.MEASUREMENT),
    ("tracked_unavailable_entity_count", "Tracked Unavailable Entities", "entities", SensorStateClass.MEASUREMENT),
    ("newly_unavailable_entity_count", "Newly Unavailable Entities", "entities", SensorStateClass.MEASUREMENT),
    ("persistent_unavailable_entity_count", "Persistent Unavailable Entities", "entities", SensorStateClass.MEASUREMENT),
    ("missing_tracked_entity_count", "Missing Tracked Entities", "entities", SensorStateClass.MEASUREMENT),
    ("unavailable_investigation_group_count", "Unavailable Investigation Groups", "groups", SensorStateClass.MEASUREMENT),
    ("availability_observation_event_count", "Unavailable Entity History Events", "events", SensorStateClass.MEASUREMENT),
    ("selected_unavailable_investigation", "Selected Unavailable Investigation", None, None),
    ("unavailable_investigation_count", "Unavailable Investigations", "investigations", SensorStateClass.MEASUREMENT),
    ("unavailable_investigations_needing_review", "Unavailable Investigations Needing Review", "investigations", SensorStateClass.MEASUREMENT),
    ("unavailable_investigations_in_progress", "Unavailable Investigations In Progress", "investigations", SensorStateClass.MEASUREMENT),
    ("unavailable_investigations_waiting", "Unavailable Investigations Waiting", "investigations", SensorStateClass.MEASUREMENT),
    ("unavailable_investigations_expected", "Unavailable Investigations Expected", "investigations", SensorStateClass.MEASUREMENT),
    ("unavailable_investigations_resolved", "Unavailable Investigations Resolved", "investigations", SensorStateClass.MEASUREMENT),
    ("actionable_unavailable_entity_count", "Actionable Unavailable Entities", "entities", SensorStateClass.MEASUREMENT),
    ("unknown_entity_count", "Unknown Entities", "entities", SensorStateClass.MEASUREMENT),
    ("actionable_unknown_entity_count", "Actionable Unknown Entities", "entities", SensorStateClass.MEASUREMENT),
    ("raw_actionable_unknown_entity_count", "Raw Actionable Unknown Entities", "entities", SensorStateClass.MEASUREMENT),
    ("classified_unknown_entity_count", "Classified Unknown Entities", "entities", SensorStateClass.MEASUREMENT),
    ("classified_unavailable_entity_count", "Classified Unavailable Entities", "entities", SensorStateClass.MEASUREMENT),
    ("classification_review_due_count", "Classification Reviews Due", "entities", SensorStateClass.MEASUREMENT),
    ("failed_config_entry_count", "Failed Integrations", "integrations", SensorStateClass.MEASUREMENT),
    ("config_entry_count", "Configured Integrations", "integrations", SensorStateClass.MEASUREMENT),
    ("integration_attention_domains", "Integration Attention Domains", "integrations", SensorStateClass.MEASUREMENT),
    ("integration_trend_domains", "Integration Trend Domains", "integrations", SensorStateClass.MEASUREMENT),
    ("tracked_issue_count", "Tracked Issues", "issues", SensorStateClass.MEASUREMENT),
    ("active_tracked_issue_count", "Active Tracked Issues", "issues", SensorStateClass.MEASUREMENT),
    ("resolved_tracked_issue_count", "Resolved Tracked Issues", "issues", SensorStateClass.MEASUREMENT),
    ("recurring_issue_count", "Recurring Issues", "issues", SensorStateClass.MEASUREMENT),
    ("active_recurring_issue_count", "Active Recurring Issues", "issues", SensorStateClass.MEASUREMENT),
    ("repair_plan_items", "Prioritized Repair Plan Items", "items", SensorStateClass.MEASUREMENT),
    ("repair_investigations", "Repair Investigations", "investigations", SensorStateClass.MEASUREMENT),
    ("selected_investigation", "Selected Investigation", None, None),
    ("core_update_status", "Core Update", None, None),
    ("supervisor_update_status", "Supervisor Update", None, None),
    ("operating_system_update_status", "Operating System Update", None, None),
    ("compatibility_status", "Compatibility Status", None, None),
    ("diagnostic_change_events", "Diagnostic Change Events", "events", SensorStateClass.MEASUREMENT),
    ("diagnostic_coverage", "Diagnostic Coverage", "%", SensorStateClass.MEASUREMENT),
    ("diagnostic_trend", "Diagnostic Trend", None, None),
    ("report_count", "Generated Reports", "reports", SensorStateClass.TOTAL_INCREASING),
]


PAGED_COLLECTIONS = {
    "newly_unavailable_entity_ids": ("newly_unavailable_entity_ids", "list"),
    "persistent_unavailable_entity_ids": ("persistent_unavailable_entity_ids", "list"),
    "missing_tracked_entity_ids": ("missing_tracked_entity_ids", "list"),
    "unavailable_investigation_groups": ("unavailable_investigation_groups", "list"),
    "classification_review_due_entities": ("classification_review_due_entities", "list"),
    "entity_classification_records": ("entity_classification_records", "list"),
    "unknown_counts_by_domain": ("unknown_counts_by_domain", "mapping"),
    "integration_attention_domains": ("integration_inventory.attention_domains", "list"),
    "failed_config_entry_domains": ("failed_config_entry_domains", "mapping"),
    "config_entry_states": ("config_entry_states", "mapping"),
    "unavailable_investigations": ("unavailable_investigations", "list"),
    "diagnostic_change_events": ("diagnostic_change_history.events", "list"),
    "repair_investigations": ("investigations", "list"),
    "recurring_issues": ("recurring_issues", "list"),
    "entity_counts_by_domain": ("entity_counts_by_domain", "mapping"),
    "unavailable_counts_by_domain": ("unavailable_counts_by_domain", "mapping"),
    "actionable_unknown_counts_by_domain": ("actionable_unknown_counts_by_domain", "mapping"),
    "availability_observation_events": ("availability_observation_events", "list"),
}


def _nested_value(data, path):
    value = data
    for part in path.split("."):
        value = value.get(part, {}) if isinstance(value, dict) else {}
    return value


def _collection_records(data, collection_key):
    path, kind = PAGED_COLLECTIONS[collection_key]
    value = _nested_value(data, path)
    if kind == "mapping":
        if not isinstance(value, dict):
            return []
        return [{"key": key, "value": item} for key, item in value.items()]
    return value if isinstance(value, list) else []


def _page_records(data, collection_key):
    records = _collection_records(data, collection_key)
    if not records:
        return []
    return pack_json_records(
        records,
        attribute_key="records",
        metadata={"collection_key": collection_key, "record_kind": PAGED_COLLECTIONS[collection_key][1]},
    )


async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities(
        HealthManagerSensor(coordinator, entry, key, name, unit, state_class)
        for key, name, unit, state_class in SENSORS
    )

    added_page_keys = set()

    def add_detail_pages():
        data = coordinator.data or {}
        entities = []
        for collection_key in PAGED_COLLECTIONS:
            try:
                pages = _page_records(data, collection_key)
            except RecordTooLargeError:
                # The source detail sensor exposes an explicit report pointer
                # through recorder_safe_attributes; no record is discarded.
                continue
            for page_number in range(1, len(pages) + 1):
                key = f"detail_page_{collection_key}_{page_number}"
                if key in added_page_keys:
                    continue
                added_page_keys.add(key)
                entities.append(
                    HealthManagerDetailPageSensor(
                        coordinator, entry, collection_key, page_number
                    )
                )
        if entities:
            async_add_entities(entities)

    add_detail_pages()
    entry.async_on_unload(coordinator.async_add_listener(add_detail_pages))


class HealthManagerSensor(CoordinatorEntity, SensorEntity):
    _attr_has_entity_name = True

    def __init__(self, coordinator, entry, key, name, unit, state_class):
        super().__init__(coordinator)
        self.key = key
        self._attr_name = name
        self._attr_unique_id = f"{entry.entry_id}_{key}"
        self._attr_native_unit_of_measurement = unit
        self._attr_state_class = state_class

    @property
    def native_value(self):
        data = self.coordinator.data or {}
        if self.key.startswith("detail_page_"):
            try:
                collection_key, page_text = self.key[len("detail_page_"):].rsplit("_", 1)
                pages = _page_records(data, collection_key)
                return len(pages[int(page_text) - 1])
            except (KeyError, ValueError, IndexError, RecordTooLargeError):
                return 0
        if self.key == "health_overview":
            return data.get("status", "unknown")
        if self.key == "report_verification":
            return data.get("report_verification", {}).get("status", "missing")
        if self.key == "compatibility_status":
            return data.get("compatibility_assessment", {}).get("overall_status", "not_assessed")
        if self.key == "integration_attention_domains":
            return data.get("integration_inventory", {}).get("attention_domain_count", 0)
        if self.key == "integration_trend_domains":
            return data.get("integration_trend_summary", {}).get("active_attention_domain_count", 0)
        if self.key == "repair_plan_items":
            return data.get("repair_plan", {}).get("item_count", 0)
        if self.key.startswith("repair_plan_page_"):
            page = int(self.key.rsplit("_", 1)[1])
            items = data.get("repair_plan", {}).get("items", [])
            return len(items[(page - 1) * 5:page * 5])
        if self.key.endswith("_details"):
            return "available"
        if self.key == "repair_investigations":
            return data.get("investigation_count", 0)
        if self.key == "availability_observation_event_count":
            return data.get("availability_observation_event_count", 0)
        if self.key == "selected_unavailable_investigation":
            selected_id = self.coordinator.selected_unavailable_investigation_id
            record = next(
                (item for item in data.get("unavailable_investigations", [])
                 if item.get("investigation_id") == selected_id),
                None,
            )
            return record.get("title") if record else "none_selected"
        if self.key == "selected_investigation":
            selected = build_selected_investigation(
                data, self.coordinator.selected_investigation_plan_id
            )["selected"]
            return selected.get("title") if selected else "none_selected"
        if self.key == "diagnostic_change_events":
            return data.get("diagnostic_change_history", {}).get("change_event_count", 0)
        if self.key == "diagnostic_coverage":
            return data.get("collection_coverage", {}).get("coverage_percent")
        if self.key == "diagnostic_trend":
            return data.get("diagnostic_trend", {}).get("overall_direction", "insufficient_data")
        if self.key.endswith("_update_status"):
            platform = self.key.removesuffix("_update_status")
            update = data.get("platform_updates", {}).get(platform, {})
            if not update.get("entity_present"):
                return "not_detected"
            if update.get("update_available") is True:
                return "update_available"
            if update.get("state") == "off":
                return "up_to_date"
            return update.get("state", "unknown")
        return data.get(self.key)

    @property
    def extra_state_attributes(self):
        attributes = self._raw_extra_state_attributes
        data = self.coordinator.data or {}
        return recorder_safe_attributes(
            attributes,
            report_path=data.get("last_report_path"),
            entity_key=self.key,
            report_verified=data.get("report_verification", {}).get("status") == "verified",
        )

    @property
    def _raw_extra_state_attributes(self):
        data = self.coordinator.data or {}

        if self.key == "report_verification":
            return data.get("report_verification", {})

        if self.key.startswith("detail_page_"):
            try:
                collection_key, page_text = self.key[len("detail_page_"):].rsplit("_", 1)
                pages = _page_records(data, collection_key)
                page_number = int(page_text)
                records = pages[page_number - 1]
                return {
                    "collection_key": collection_key,
                    "record_kind": PAGED_COLLECTIONS[collection_key][1],
                    "page": page_number,
                    "page_count": len(pages),
                    "total_records": len(_collection_records(data, collection_key)),
                    "records": records,
                    "note": "Records are paginated by serialized UTF-8 size; no records are silently truncated.",
                }
            except (KeyError, ValueError, IndexError, RecordTooLargeError) as err:
                return {
                    "collection_key": self.key,
                    "page_error": str(err),
                    "details_preserved_in_report": data.get("report_verification", {}).get("status") == "verified",
                    "report_verification_status": data.get("report_verification", {}).get("status", "missing"),
                    "full_details_report": data.get("last_report_path"),
                }

        # Summary entities intentionally stay small. Detailed records live on
        # dedicated entities so Recorder can persist them independently.
        if self.key in {"status", "health_overview"}:
            return {
                "last_assessment": data.get("last_assessment"),
                "last_report": data.get("last_report"),
                "report_count": data.get("report_count", 0),
                "active_issues": data.get("active_issues", 0),
                "unavailable_entity_count": data.get("unavailable_entity_count", 0),
                "actionable_unavailable_entity_count": data.get("actionable_unavailable_entity_count", 0),
                "persistent_unavailable_entity_count": data.get("persistent_unavailable_entity_count", 0),
                "unknown_entity_count": data.get("unknown_entity_count", 0),
                "actionable_unknown_entity_count": data.get("actionable_unknown_entity_count", 0),
                "failed_config_entry_count": data.get("failed_config_entry_count", 0),
                "classification_review_due_count": data.get("classification_review_due_count", 0),
                "config_entry_count": data.get("config_entry_count", 0),
                "collection_coverage": {
                    "coverage_percent": data.get("collection_coverage", {}).get("coverage_percent")
                },
                "compatibility_assessment": {
                    "overall_status": data.get("compatibility_assessment", {}).get("overall_status", "not_assessed")
                },
                "diagnostic_trend": {
                    "overall_direction": data.get("diagnostic_trend", {}).get("overall_direction", "insufficient_data")
                },
                "platform_update_states": {
                    key: value.get("state", "unknown")
                    for key, value in data.get("platform_updates", {}).items()
                    if isinstance(value, dict)
                },
                "detail_entities": [
                    "sensor.unavailable_details", "sensor.unknown_details",
                    "sensor.integration_details", "sensor.investigation_details",
                    "sensor.diagnostic_details", "sensor.diagnostic_report_verification",
                ],
                "repair_plan_item_count": data.get("repair_plan", {}).get("item_count", 0),
                "repair_plan_page_count": min(
                    10, (len(data.get("repair_plan", {}).get("items", [])) + 4) // 5
                ),
            }

        if self.key == "unavailable_details":
            return {
                "newly_unavailable_entity_ids": data.get("newly_unavailable_entity_ids", []),
                "persistent_unavailable_entity_ids": data.get("persistent_unavailable_entity_ids", []),
                "missing_tracked_entity_ids": data.get("missing_tracked_entity_ids", []),
                "unavailable_investigation_groups": data.get("unavailable_investigation_groups", []),
                "unavailable_entity_count": data.get("unavailable_entity_count", 0),
                "tracked_unavailable_entity_count": data.get("tracked_unavailable_entity_count", 0),
                "newly_unavailable_entity_count": data.get("newly_unavailable_entity_count", 0),
                "persistent_unavailable_entity_count": data.get("persistent_unavailable_entity_count", 0),
                "missing_tracked_entity_count": data.get("missing_tracked_entity_count", 0),
                "unavailable_investigation_group_count": data.get("unavailable_investigation_group_count", 0),
            }
        if self.key == "unknown_details":
            return {
                "entity_classification_counts": data.get("entity_classification_counts", {}),
                "unknown_counts_by_domain": data.get("unknown_counts_by_domain", {}),
                "classification_review_due_entities": data.get("classification_review_due_entities", []),
                "unknown_entity_count": data.get("unknown_entity_count", 0),
                "actionable_unknown_entity_count": data.get("actionable_unknown_entity_count", 0),
                "raw_actionable_unknown_entity_count": data.get("raw_actionable_unknown_entity_count", 0),
                "classified_unknown_entity_count": data.get("classified_unknown_entity_count", 0),
                "classification_review_due_count": data.get("classification_review_due_count", 0),
            }
        if self.key == "integration_details":
            return {
                "integration_inventory": data.get("integration_inventory", {}),
                "failed_config_entry_domains": data.get("failed_config_entry_domains", {}),
                "config_entry_states": data.get("config_entry_states", {}),
                "integration_trend_summary": data.get("integration_trend_summary", {}),
                "config_entry_count": data.get("config_entry_count", 0),
                "failed_config_entry_count": data.get("failed_config_entry_count", 0),
                "integration_attention_domains": data.get("integration_inventory", {}).get("attention_domains", []),
            }
        if self.key == "investigation_details":
            return {
                "unavailable_investigations": data.get("unavailable_investigations", []),
                "unavailable_investigation_count": data.get("unavailable_investigation_count", 0),
                "unavailable_investigation_status_counts": data.get("unavailable_investigation_status_counts", {}),
                "unavailable_investigations_needing_review": data.get("unavailable_investigations_needing_review", 0),
                "unavailable_investigations_in_progress": data.get("unavailable_investigations_in_progress", 0),
                "unavailable_investigations_waiting": data.get("unavailable_investigations_waiting", 0),
                "unavailable_investigations_expected": data.get("unavailable_investigations_expected", 0),
                "unavailable_investigations_resolved": data.get("unavailable_investigations_resolved", 0),
            }
        if self.key == "diagnostic_details":
            return {
                "platform_updates": data.get("platform_updates", {}),
                "compatibility_assessment": data.get("compatibility_assessment", {}),
                "diagnostic_change_history": data.get("diagnostic_change_history", {}),
                "collection_coverage": data.get("collection_coverage", {}),
                "diagnostic_trend": data.get("diagnostic_trend", {}),
                "integration_trend_summary": data.get("integration_trend_summary", {}),
                "report_count": data.get("report_count", 0),
                "last_ai_repair_prompt_path": data.get("last_ai_repair_prompt_path"),
                "repair_investigations": data.get("investigations", []),
                "investigation_status_counts": data.get("investigation_status_counts", {}),
                "recurring_issues": data.get("recurring_issues", []),
                "recurring_issue_count": data.get("recurring_issue_count", 0),
                "active_recurring_issue_count": data.get("active_recurring_issue_count", 0),
                "entity_count": data.get("entity_count"),
                "entity_counts_by_domain": data.get("entity_counts_by_domain", {}),
                "unavailable_counts_by_domain": data.get("unavailable_counts_by_domain", {}),
                "unknown_counts_by_domain": data.get("unknown_counts_by_domain", {}),
                "actionable_unknown_counts_by_domain": data.get("actionable_unknown_counts_by_domain", {}),
            }
        if self.key == "repair_plan_items":
            plan = data.get("repair_plan", {})
            return {
                "item_count": plan.get("item_count", 0),
                "page_count": min(10, (len(plan.get("items", [])) + 4) // 5),
                "priority_order": plan.get("priority_order", []),
                "omitted_item_count": plan.get("omitted_item_count", 0),
                "scope_note": plan.get("scope_note"),
                "detail_entities": [
                    f"sensor.repair_plan_page_{page}"
                    for page in range(1, min(10, (len(plan.get("items", [])) + 4) // 5) + 1)
                ],
            }
        if self.key.startswith("repair_plan_page_"):
            page = int(self.key.rsplit("_", 1)[1])
            plan = data.get("repair_plan", {})
            items = plan.get("items", [])
            return {
                "items": items[(page - 1) * 5:page * 5],
                "page": page,
                "page_size": 5,
                "total_items": plan.get("item_count", 0),
                "note": "All plan entries are advisory; each repair requires explicit user approval.",
            }
        if self.key == "integration_trend_domains":
            return data.get("integration_trend_summary", {})
        if self.key == "repair_investigations":
            return {
                "investigations": data.get("investigations", []),
                "status_counts": data.get("investigation_status_counts", {}),
                "retained_limit": 50,
            }
        if self.key == "selected_investigation":
            selected_id = self.coordinator.selected_investigation_plan_id
            selected_data = build_selected_investigation(data, selected_id)
            return {
                **selected_data,
                "selection_required": selected_data["selected"] is None,
                "selection_stale": selected_id is not None and selected_data["selected"] is None,
                "scope_note": "Finding details come from the latest generated repair plan. Investigation status is a user tracking label, not verification.",
            }
        if self.key == "availability_observation_event_count":
            return {
                "events": data.get("availability_observation_events", []),
                "event_list_limit": AVAILABILITY_EVENT_LIST_LIMIT,
                "storage_retention_limit": AVAILABILITY_STORAGE_EVENT_LIMIT,
                "retained_limit": AVAILABILITY_EVENT_LIST_LIMIT,
                "note": (
                    "The events attribute exposes the most recent "
                    f"{AVAILABILITY_EVENT_LIST_LIMIT} events, including availability transitions, "
                    "missing/returned entities, source changes, and user-investigation "
                    "start/status updates; local storage retains up to "
                    f"{AVAILABILITY_STORAGE_EVENT_LIMIT} events. "
                    "A missing entity is not automatically treated as recovered. "
                    "retained_limit is a legacy alias for event_list_limit."
                ),
            }
        if self.key == "selected_unavailable_investigation":
            selected_id = self.coordinator.selected_unavailable_investigation_id
            record = next(
                (item for item in data.get("unavailable_investigations", [])
                 if item.get("investigation_id") == selected_id),
                None,
            )
            return {
                "selected_investigation_id": selected_id,
                "investigation": record,
                "selection_required": record is None,
                "note": "Status and notes are user-managed tracking metadata. Expected and Resolved never classify or suppress entities.",
            }
        if self.key == "integration_attention_domains":
            return {
                "domains": data.get("integration_inventory", {}).get("attention_domains", []),
                "truncated": data.get("integration_inventory", {}).get("attention_domains_truncated", False),
            }
        if self.key.endswith("_update_status"):
            platform = self.key.removesuffix("_update_status")
            return data.get("platform_updates", {}).get(platform, {})
        return {}



class HealthManagerDetailPageSensor(HealthManagerSensor):
    """A size-aware page of one diagnostic collection."""

    def __init__(self, coordinator, entry, collection_key, page_number):
        key = f"detail_page_{collection_key}_{page_number}"
        super().__init__(
            coordinator,
            entry,
            key,
            f"Detail Page {collection_key.replace('_', ' ').title()} {page_number}",
            "records",
            SensorStateClass.MEASUREMENT,
        )
        self._attr_suggested_object_id = key
