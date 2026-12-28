"""Small, privacy-conscious persistence helpers for diagnostic issue history."""

from datetime import datetime, timezone

MAX_HISTORY_ITEMS = 100
NON_ISSUE_IDS = {"no_rule_triggered"}


def _occurrence_count(value):
    """Normalize a persisted occurrence counter without failing recovery."""
    if isinstance(value, bool):
        return 0
    try:
        return min(2_147_483_647, max(0, int(value)))
    except (TypeError, ValueError, OverflowError):
        return 0


def update_issue_history(existing, recommendations, now=None):
    """Update issue lifecycle metadata without storing entity IDs or log text."""
    timestamp = now or datetime.now(timezone.utc).isoformat()
    history = {
        key: {**value, "occurrences": _occurrence_count(value.get("occurrences", 0))}
        for key, value in (existing or {}).items()
        if isinstance(key, str) and isinstance(value, dict)
    }
    active_ids = set()

    for item in recommendations:
        issue_id = item.get("id")
        if not isinstance(issue_id, str) or issue_id in NON_ISSUE_IDS:
            continue
        active_ids.add(issue_id)
        previous = history.get(issue_id, {})
        was_resolved = previous.get("status") == "resolved"
        history[issue_id] = {
            "title": str(item.get("title", issue_id))[:160],
            "severity": str(item.get("severity", "info"))[:16],
            "status": "active",
            "first_seen": previous.get("first_seen", timestamp),
            "last_seen": timestamp,
            "last_resolved_at": previous.get("last_resolved_at") or previous.get("resolved_at"),
            "resolved_at": None,
            "occurrences": _occurrence_count(previous.get("occurrences", 0)) + (1 if not previous or was_resolved else 0),
        }

    for issue_id, item in history.items():
        if issue_id not in active_ids and item.get("status") == "active":
            item["status"] = "resolved"
            item["resolved_at"] = timestamp
            item["last_resolved_at"] = timestamp

    ordered = sorted(
        history.items(),
        key=lambda pair: (pair[1].get("status") == "active", pair[1].get("last_seen", "")),
        reverse=True,
    )
    return dict(ordered[:MAX_HISTORY_ITEMS])


def summarize_issue_history(history):
    """Return aggregate lifecycle counts and a bounded recurring-issue summary."""
    records = history or {}
    items = records.values()
    active = sum(item.get("status") == "active" for item in items)
    total = len(records)
    recurring = []
    for issue_id, item in records.items():
        occurrences = item.get("occurrences", 0)
        if not isinstance(occurrences, int) or isinstance(occurrences, bool) or occurrences < 2:
            continue
        recurring.append({
            "issue_id": issue_id,
            "title": str(item.get("title", issue_id))[:160],
            "severity": str(item.get("severity", "info"))[:16],
            "status": item.get("status", "unknown"),
            "occurrences": occurrences,
            "first_seen": item.get("first_seen"),
            "last_seen": item.get("last_seen"),
            "last_resolved_at": item.get("last_resolved_at"),
        })
    recurring.sort(
        key=lambda item: (
            item["status"] == "active",
            item["occurrences"],
            item["last_seen"] or "",
        ),
        reverse=True,
    )
    return {
        "tracked_issue_count": total,
        "active_tracked_issue_count": active,
        "resolved_tracked_issue_count": total - active,
        "recurring_issue_count": len(recurring),
        "active_recurring_issue_count": sum(item["status"] == "active" for item in recurring),
        "recurring_issues": recurring[:20],
    }
