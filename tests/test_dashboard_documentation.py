"""Regression checks for the native dashboard's sensor ownership contract."""

from pathlib import Path


ROOT = Path(__file__).parents[1]
DASHBOARD = (ROOT / "docs" / "DASHBOARD.md").read_text(encoding="utf-8")


def test_unavailable_groups_are_read_from_their_detail_sensor():
    assert "state_attr('sensor.unavailable_details', 'unavailable_investigation_groups')" in DASHBOARD
    assert "state_attr('sensor.health_overview', 'unavailable_investigation_groups')" not in DASHBOARD


def test_integration_attention_domains_are_read_from_their_detail_sensor():
    assert "state_attr('sensor.integration_details', 'integration_attention_domains')" in DASHBOARD
    assert "state_attr('sensor.health_status', 'integration_attention_domains')" not in DASHBOARD


def test_focused_repair_history_is_not_a_standalone_markdown_card():
    assert "title: Repair investigation history" not in DASHBOARD
    assert "No separate Markdown card is required." in DASHBOARD
