from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from datetime import datetime, timezone

MODULE_PATH = Path(__file__).parents[1] / "custom_components" / "home_assistant_health_manager" / "storage.py"
SPEC = spec_from_file_location("health_manager_storage", MODULE_PATH)
STORAGE = module_from_spec(SPEC)
SPEC.loader.exec_module(STORAGE)


def test_schedule_normalization_initializes_missing_fields_deterministically():
    now = datetime(2026, 11, 15, tzinfo=timezone.utc)
    result = STORAGE.normalize_schedule_data({}, now)
    assert result["next_weekly"] == "2026-11-22T00:00:00+00:00"
    assert result["next_monthly"] == "2026-12-15T00:00:00+00:00"
    assert result["issue_history"] == {}
    assert result["investigation_history"] == []
    assert result["report_count"] == 0


def test_schedule_normalization_recovers_from_invalid_top_level_data():
    result = STORAGE.normalize_schedule_data(["unexpected", "stored", "shape"])
    assert isinstance(result, dict)
    assert result["issue_history"] == {}
    assert result["change_history"] == []
    assert result["trend_history"] == []


def test_schedule_normalization_repairs_malformed_fields_and_preserves_valid_history():
    valid_issue = {"status": "active", "occurrences": 2}
    valid_investigation = {"plan_id": "mqtt", "status": "in_progress"}
    source = {
        "issue_history": {"mqtt": valid_issue, "broken": "not-a-record"},
        "change_history": None,
        "trend_history": [{"timestamp": "2026-12-01T00:00:00+00:00", "sample": 1}, "corrupt-record"],
        "integration_trend_history": {},
        "investigation_history": [valid_investigation, None],
        "last_repair_plan": None,
        "last_compatibility": [],
        "report_count": -3,
        "custom_future_key": "preserved",
    }
    result = STORAGE.normalize_schedule_data(source)
    assert result["issue_history"] == {"mqtt": valid_issue}
    assert result["change_history"] == []
    assert result["trend_history"] == [{"timestamp": "2026-12-01T00:00:00+00:00", "sample": 1}]
    assert result["integration_trend_history"] == []
    assert result["investigation_history"] == [valid_investigation]
    assert result["last_repair_plan"] == {}
    assert result["last_compatibility"] == {}
    assert result["report_count"] == 0
    assert result["custom_future_key"] == "preserved"


def test_schedule_normalization_rejects_boolean_report_count():
    result = STORAGE.normalize_schedule_data({"report_count": True})
    assert result["report_count"] == 0


def test_schedule_normalization_discards_invalid_last_report_path():
    result = STORAGE.normalize_schedule_data({"last_report_path": {"unexpected": "shape"}})
    assert "last_report_path" not in result


def test_schedule_recovery_bounds_each_history_to_its_existing_retention_limit():
    source = {
        "change_history": [{"timestamp": str(i)} for i in range(20)],
        "trend_history": [{"timestamp": str(i)} for i in range(100)],
        "integration_trend_history": [{"timestamp": str(i)} for i in range(100)],
        "investigation_history": [
            {"plan_id": f"plan_{i}", "last_updated": f"{i:03d}"}
            for i in range(60)
        ],
        "issue_history": {
            f"issue_{i}": {"status": "resolved", "last_seen": f"{i:03d}"}
            for i in range(120)
        },
    }
    result = STORAGE.normalize_schedule_data(source)
    assert len(result["change_history"]) == STORAGE.MAX_CHANGE_HISTORY
    assert result["change_history"][0]["timestamp"] == "8"
    assert result["change_history"][-1]["timestamp"] == "19"
    assert len(result["trend_history"]) == STORAGE.MAX_TREND_HISTORY
    assert result["trend_history"][0]["timestamp"] == "10"
    assert len(result["integration_trend_history"]) == STORAGE.MAX_INTEGRATION_TREND_HISTORY
    assert result["integration_trend_history"][0]["timestamp"] == "10"
    assert len(result["investigation_history"]) == STORAGE.MAX_INVESTIGATION_HISTORY
    assert result["investigation_history"][0]["plan_id"] == "plan_59"
    assert len(result["issue_history"]) == STORAGE.MAX_ISSUE_HISTORY
    assert "issue_119" in result["issue_history"]
    assert "issue_19" not in result["issue_history"]


def test_schedule_recovery_prioritizes_active_issues_before_recent_resolved_issues():
    issues = {
        f"resolved_{i}": {"status": "resolved", "last_seen": f"{i:03d}"}
        for i in range(110)
    }
    issues.update({
        f"active_{i}": {"status": "active", "last_seen": f"{i:03d}"}
        for i in range(5)
    })
    recovered = STORAGE.normalize_schedule_data({"issue_history": issues})["issue_history"]
    assert len(recovered) == STORAGE.MAX_ISSUE_HISTORY
    assert all(recovered[f"active_{i}"]["status"] == "active" for i in range(5))
    assert "resolved_109" in recovered
    assert "resolved_0" not in recovered


def test_schedule_recovery_sorts_investigations_by_latest_update_before_truncating():
    records = [
        {"plan_id": f"plan_{i}", "last_updated": f"{i:03d}"}
        for i in range(60)
    ]
    records.append({"plan_id": "malformed_timestamp", "last_updated": None})
    recovered = STORAGE.normalize_schedule_data({"investigation_history": records})["investigation_history"]
    assert len(recovered) == STORAGE.MAX_INVESTIGATION_HISTORY
    assert recovered[0]["plan_id"] == "plan_59"
    assert all(item["plan_id"] != "plan_0" for item in recovered)
    assert all(item["plan_id"] != "malformed_timestamp" for item in recovered)
