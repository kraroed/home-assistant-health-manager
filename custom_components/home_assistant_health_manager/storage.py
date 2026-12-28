"""Defensive normalization for persisted coordinator data."""

from datetime import datetime, timedelta, timezone

# Keep these recovery limits aligned with the corresponding history helpers:
# change_history.MAX_CHANGE_EVENTS, trend_history.MAX_TREND_POINTS,
# integration_trends.MAX_INTEGRATION_TREND_POINTS,
# investigation_history.MAX_INVESTIGATIONS, and history.MAX_HISTORY_ITEMS.
MAX_CHANGE_HISTORY = 12
MAX_TREND_HISTORY = 90
MAX_INTEGRATION_TREND_HISTORY = 90
MAX_INVESTIGATION_HISTORY = 50
MAX_ISSUE_HISTORY = 100


def _timestamp(item, key):
    value = item.get(key)
    return value if isinstance(value, str) else ""


def normalize_schedule_data(value, now=None):
    """Return a safe, bounded schedule dictionary while preserving valid history."""
    if not isinstance(value, dict):
        value = {}
    else:
        value = dict(value)

    now = now or datetime.now(timezone.utc)
    value.setdefault("next_weekly", (now + timedelta(days=7)).isoformat())
    value.setdefault("next_monthly", (now + timedelta(days=30)).isoformat())

    raw_issues = value.get("issue_history")
    if isinstance(raw_issues, dict):
        issues = {
            key: item
            for key, item in raw_issues.items()
            if isinstance(key, str) and isinstance(item, dict)
        }
        # Match update_issue_history(): active issues take precedence, followed
        # by the most recently observed/resolved records.
        ordered_issues = sorted(
            issues.items(),
            key=lambda pair: (
                pair[1].get("status") == "active",
                _timestamp(pair[1], "last_seen"),
            ),
            reverse=True,
        )
        value["issue_history"] = dict(ordered_issues[:MAX_ISSUE_HISTORY])
    else:
        value["issue_history"] = {}

    list_limits = {
        "change_history": MAX_CHANGE_HISTORY,
        "trend_history": MAX_TREND_HISTORY,
        "integration_trend_history": MAX_INTEGRATION_TREND_HISTORY,
    }
    for key, limit in list_limits.items():
        stored_list = value.get(key)
        valid = (
            [
                item for item in stored_list
                if isinstance(item, dict)
                and isinstance(item.get("timestamp"), str)
            ]
            if isinstance(stored_list, list)
            else []
        )
        value[key] = valid[-limit:]

    stored_investigations = value.get("investigation_history")
    investigations = (
        [item for item in stored_investigations if isinstance(item, dict)]
        if isinstance(stored_investigations, list)
        else []
    )
    investigations.sort(
        key=lambda item: _timestamp(item, "last_updated"),
        reverse=True,
    )
    value["investigation_history"] = investigations[:MAX_INVESTIGATION_HISTORY]

    if not isinstance(value.get("last_repair_plan"), dict):
        value["last_repair_plan"] = {}
    if not isinstance(value.get("last_compatibility"), dict):
        value["last_compatibility"] = {}

    if not isinstance(value.get("last_report_path"), str):
        value.pop("last_report_path", None)

    value.setdefault("report_count", 0)
    report_count = value.get("report_count", 0)
    if isinstance(report_count, bool) or not isinstance(report_count, int) or report_count < 0:
        value["report_count"] = 0

    return value
