import asyncio
import importlib.util
import sys
import threading
import types
from pathlib import Path


ROOT = Path(__file__).parents[1]
INTEGRATION = ROOT / "custom_components" / "home_assistant_health_manager"

package = types.ModuleType("health_manager_report_test")
package.__path__ = []
sys.modules[package.__name__] = package
const = types.ModuleType("health_manager_report_test.const")
const.DOMAIN = "home_assistant_health_manager"
const.REPORT_DIR = "health_manager/reports"
sys.modules[const.__name__] = const

spec = importlib.util.spec_from_file_location(
    "health_manager_report_test.report", INTEGRATION / "report.py"
)
REPORT = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = REPORT
spec.loader.exec_module(REPORT)


def _make_report_artifacts(directory, base):
    for suffix in (".json", ".txt", ".zip", "_ai_repair_prompt.md"):
        (directory / f"{base}{suffix}").write_text("report artifact", encoding="utf-8")


def test_reconcile_removes_uncommitted_partial_report(tmp_path):
    base = "health_report_20261115T120000000000Z"
    _make_report_artifacts(tmp_path, base)
    (tmp_path / f".{base}.pending").touch()
    staging = tmp_path / ".health_report_abandoned"
    staging.mkdir()
    (staging / "partial").write_text("partial", encoding="utf-8")

    REPORT._reconcile_report_transactions_sync(tmp_path, None)

    assert not list(tmp_path.glob(f"{base}*"))
    assert not (tmp_path / f".{base}.pending").exists()
    assert not staging.exists()


def test_reconcile_finalizes_report_committed_before_restart(tmp_path):
    base = "health_report_20261115T120000000000Z"
    _make_report_artifacts(tmp_path, base)
    (tmp_path / f".{base}.pending").touch()

    REPORT._reconcile_report_transactions_sync(tmp_path, str(tmp_path / f"{base}.zip"))

    assert (tmp_path / f"{base}.zip").exists()
    assert (tmp_path / f".{base}.complete").exists()
    assert not (tmp_path / f".{base}.pending").exists()



def test_reconcile_removes_focused_prompt_not_committed_to_store(tmp_path):
    prompt = "focused_repair_mqtt_20261115T120000000000Z.md"
    (tmp_path / prompt).write_text("prompt", encoding="utf-8")
    (tmp_path / f".{prompt}.pending").touch()

    REPORT._reconcile_focused_prompt_transactions_sync(tmp_path, set())

    assert not (tmp_path / prompt).exists()
    assert not (tmp_path / f".{prompt}.pending").exists()


def test_reconcile_preserves_focused_prompt_committed_to_store(tmp_path):
    prompt = "focused_repair_mqtt_20261115T120000000000Z.md"
    (tmp_path / prompt).write_text("prompt", encoding="utf-8")
    (tmp_path / f".{prompt}.pending").touch()

    REPORT._reconcile_focused_prompt_transactions_sync(tmp_path, {prompt})

    assert (tmp_path / prompt).read_text(encoding="utf-8") == "prompt"
    assert not (tmp_path / f".{prompt}.pending").exists()



def _write_report(REPORT, directory, **overrides):
    values = {
        "directory_path": directory,
        "snapshot": {"collected_at": "2026-11-15T12:00:00+00:00", "entity_count": 1},
        "analysis": {"assessment_type": "weekly_diagnostic", "level_counts": {}},
        "sanitized_log": None,
        "redaction_counts": {},
        "recommendations": [],
        "issue_history": {},
        "issue_summary": {},
        "repair_prompt": "Review diagnostics carefully.",
        "compatibility": {},
        "change_summary": {},
        "retention_days": 90,
    }
    values.update(overrides)
    return REPORT._write_report_sync(**values)


def test_report_staging_failure_leaves_no_published_artifacts_or_marker(tmp_path, monkeypatch):
    def fail_zip(*args, **kwargs):
        raise OSError("simulated ZIP write failure")

    monkeypatch.setattr(REPORT.zipfile, "ZipFile", fail_zip)

    try:
        _write_report(REPORT, tmp_path)
    except OSError as err:
        assert "simulated ZIP write failure" in str(err)
    else:
        raise AssertionError("expected ZIP write failure")

    assert not list(tmp_path.glob("health_report_*"))
    assert not list(tmp_path.glob(".health_report_*.pending"))
    assert not list(tmp_path.glob(".health_report_*"))


def test_partial_publication_is_removed_during_reconciliation(tmp_path, monkeypatch):
    original_replace = REPORT.os.replace
    calls = {"count": 0}

    def fail_during_publish(source, destination):
        calls["count"] += 1
        if calls["count"] == 3:
            raise OSError("simulated publication interruption")
        return original_replace(source, destination)

    monkeypatch.setattr(REPORT.os, "replace", fail_during_publish)

    try:
        _write_report(REPORT, tmp_path)
    except OSError as err:
        assert "simulated publication interruption" in str(err)
    else:
        raise AssertionError("expected publication failure")

    pending = list(tmp_path.glob(".health_report_*.pending"))
    assert len(pending) == 1
    assert list(tmp_path.glob("health_report_*"))

    REPORT._reconcile_report_transactions_sync(tmp_path, None)

    assert not list(tmp_path.glob("health_report_*"))
    assert not list(tmp_path.glob(".health_report_*.pending"))


def test_committed_report_survives_reconciliation_and_retention_cleanup(tmp_path):
    old = tmp_path / "health_report_20200101T000000000000Z.zip"
    old.write_text("old", encoding="utf-8")
    import os
    import time
    old_time = time.time() - 400 * 24 * 60 * 60
    os.utime(old, (old_time, old_time))

    path = _write_report(REPORT, tmp_path, retention_days=90)
    assert Path(path).exists()
    assert not old.exists()

    REPORT._reconcile_report_transactions_sync(tmp_path, path)

    assert Path(path).exists()
    assert Path(path).with_name(f".{Path(path).stem}.complete").exists()


def test_cancelled_report_writer_removes_artifacts_after_worker_finishes(tmp_path, monkeypatch):
    started = threading.Event()
    release = threading.Event()
    base = "health_report_cancelled"

    def slow_writer(directory, *args):
        directory = Path(directory)
        for suffix in (".json", ".txt", ".zip", "_ai_repair_prompt.md"):
            (directory / f"{base}{suffix}").write_text("partial", encoding="utf-8")
        (directory / f".{base}.pending").touch()
        started.set()
        release.wait(timeout=5)
        return str(directory / f"{base}.zip")

    monkeypatch.setattr(REPORT, "_write_report_sync", slow_writer)
    hass = types.SimpleNamespace(
        data={}, config=types.SimpleNamespace(path=lambda value: str(tmp_path))
    )

    async def run():
        task = asyncio.create_task(REPORT.write_report(
            hass, {}, {}, None, {}, []
        ))
        assert await asyncio.to_thread(started.wait, 2)
        task.cancel()
        release.set()
        try:
            await task
        except asyncio.CancelledError:
            pass
        else:
            raise AssertionError("expected cancellation")

    asyncio.run(run())
    assert not list(tmp_path.glob(f"{base}*"))
    assert not (tmp_path / f".{base}.pending").exists()


def test_cancelled_focused_prompt_writer_removes_artifacts_after_worker_finishes(tmp_path, monkeypatch):
    started = threading.Event()
    release = threading.Event()

    def slow_writer(directory, safe_id, stamp, prompt, retention_days, preserved_paths=None):
        directory = Path(directory)
        path = directory / f"focused_repair_{safe_id}_{stamp}.md"
        path.with_name(f".{path.name}.pending").touch()
        path.write_text(prompt, encoding="utf-8")
        started.set()
        release.wait(timeout=5)
        return str(path)

    monkeypatch.setattr(REPORT, "_write_focused_prompt_sync", slow_writer)
    hass = types.SimpleNamespace(
        data={}, config=types.SimpleNamespace(path=lambda value: str(tmp_path))
    )

    async def run():
        task = asyncio.create_task(REPORT.write_focused_repair_prompt(
            hass, "mqtt", "Review this repair"
        ))
        assert await asyncio.to_thread(started.wait, 2)
        task.cancel()
        release.set()
        try:
            await task
        except asyncio.CancelledError:
            pass
        else:
            raise AssertionError("expected cancellation")

    asyncio.run(run())
    assert not list(tmp_path.glob("focused_repair_*.md"))
    assert not list(tmp_path.glob(".focused_repair_*.pending"))



def test_retention_removes_every_expired_report_artifact_and_completion_marker(tmp_path):
    base = "health_report_20200101T000000000000Z"
    _make_report_artifacts(tmp_path, base)
    complete = tmp_path / f".{base}.complete"
    complete.touch()
    import os
    import time
    old_time = time.time() - 400 * 24 * 60 * 60
    for artifact in tmp_path.glob(f"{base}*"):
        os.utime(artifact, (old_time, old_time))
    # Completion markers are created after the Store save and are therefore
    # newer than their report artifacts; retention still removes them.

    new_path = _write_report(REPORT, tmp_path, retention_days=90)

    assert Path(new_path).exists()
    assert not list(tmp_path.glob(f"{base}*"))
    assert not complete.exists()


def test_retention_does_not_delete_pending_transaction_marker(tmp_path):
    base = "health_report_20200101T000000000000Z"
    _make_report_artifacts(tmp_path, base)
    pending = tmp_path / f".{base}.pending"
    pending.touch()
    import os
    import time
    old_time = time.time() - 400 * 24 * 60 * 60
    for artifact in list(tmp_path.glob(f"{base}*")) + [pending]:
        os.utime(artifact, (old_time, old_time))

    _write_report(REPORT, tmp_path, retention_days=90)

    # Pending markers are recovery signals; ordinary retention must not
    # delete any part of the artifact set before startup reconciliation.
    assert pending.exists()
    assert all((tmp_path / f"{base}{suffix}").exists()
               for suffix in (".json", ".txt", ".zip", "_ai_repair_prompt.md"))


def test_reconcile_keeps_only_store_referenced_report_among_pending_transactions(tmp_path):
    committed_base = "health_report_20261115T120000000000Z"
    abandoned_base = "health_report_20261115T120100000000Z"
    _make_report_artifacts(tmp_path, committed_base)
    _make_report_artifacts(tmp_path, abandoned_base)
    committed_pending = tmp_path / f".{committed_base}.pending"
    abandoned_pending = tmp_path / f".{abandoned_base}.pending"
    committed_pending.touch()
    abandoned_pending.touch()

    REPORT._reconcile_report_transactions_sync(
        tmp_path, str(tmp_path / f"{committed_base}.zip")
    )

    assert (tmp_path / f"{committed_base}.zip").exists()
    assert (tmp_path / f".{committed_base}.complete").exists()
    assert not committed_pending.exists()
    assert not list(tmp_path.glob(f"{abandoned_base}*"))
    assert not abandoned_pending.exists()


def test_reconcile_does_not_commit_report_when_only_a_different_artifact_is_referenced(tmp_path):
    base = "health_report_20261115T120000000000Z"
    _make_report_artifacts(tmp_path, base)
    pending = tmp_path / f".{base}.pending"
    pending.touch()

    REPORT._reconcile_report_transactions_sync(
        tmp_path, str(tmp_path / f"{base}.json")
    )

    assert not list(tmp_path.glob(f"{base}*"))
    assert not pending.exists()
    assert not (tmp_path / f".{base}.complete").exists()


def test_focused_prompt_retention_preserves_store_referenced_prompt(tmp_path):
    import os
    import time

    old_prompt = tmp_path / "focused_repair_mqtt_20200101T000000000000Z.md"
    old_prompt.write_text("saved investigation prompt", encoding="utf-8")
    old_time = time.time() - 400 * 24 * 60 * 60
    os.utime(old_prompt, (old_time, old_time))

    REPORT._write_focused_prompt_sync(
        tmp_path,
        "zigbee",
        "20261115T120000000000Z",
        "new prompt",
        90,
        {str(old_prompt)},
    )

    assert old_prompt.read_text(encoding="utf-8") == "saved investigation prompt"
    assert len(list(tmp_path.glob("focused_repair_*.md"))) == 2


def test_focused_prompt_retention_removes_expired_unreferenced_prompt(tmp_path):
    import os
    import time

    old_prompt = tmp_path / "focused_repair_mqtt_20200101T000000000000Z.md"
    old_prompt.write_text("expired prompt", encoding="utf-8")
    old_time = time.time() - 400 * 24 * 60 * 60
    os.utime(old_prompt, (old_time, old_time))

    REPORT._write_focused_prompt_sync(
        tmp_path,
        "zigbee",
        "20261115T120000000000Z",
        "new prompt",
        90,
        set(),
    )

    assert not old_prompt.exists()
    assert len(list(tmp_path.glob("focused_repair_*.md"))) == 1



def test_focused_prompt_retention_preserves_pending_transaction_until_reconciliation(tmp_path):
    import os
    import time

    pending_prompt = tmp_path / "focused_repair_mqtt_20200101T000000000000Z.md"
    pending_prompt.write_text("prompt being committed", encoding="utf-8")
    marker = pending_prompt.with_name(f".{pending_prompt.name}.pending")
    marker.touch()
    old_time = time.time() - 400 * 24 * 60 * 60
    os.utime(pending_prompt, (old_time, old_time))
    os.utime(marker, (old_time, old_time))

    REPORT._write_focused_prompt_sync(
        tmp_path,
        "zigbee",
        "20261115T120000000000Z",
        "new prompt",
        90,
        set(),
    )

    assert pending_prompt.read_text(encoding="utf-8") == "prompt being committed"
    assert marker.exists()



def test_reconcile_does_not_finalize_store_referenced_report_when_zip_is_missing(tmp_path):
    base = "health_report_20261115T120000000000Z"
    # Simulate an incomplete artifact set whose ZIP (the Store's canonical
    # reference) is missing even though other published files remain.
    for suffix in (".json", ".txt", "_ai_repair_prompt.md"):
        (tmp_path / f"{base}{suffix}").write_text("partial", encoding="utf-8")
    pending = tmp_path / f".{base}.pending"
    pending.touch()

    REPORT._reconcile_report_transactions_sync(
        tmp_path, str(tmp_path / f"{base}.zip")
    )

    assert not list(tmp_path.glob(f"{base}*"))
    assert not pending.exists()
    assert not (tmp_path / f".{base}.complete").exists()



def test_report_reconciliation_retains_marker_when_artifact_cleanup_fails(tmp_path, monkeypatch):
    base = "health_report_20261115T120000000000Z"
    _make_report_artifacts(tmp_path, base)
    marker = tmp_path / f".{base}.pending"
    marker.touch()
    original_unlink = Path.unlink

    def fail_one_artifact(path, *args, **kwargs):
        if path.name == f"{base}.txt":
            raise OSError("simulated temporary filesystem failure")
        return original_unlink(path, *args, **kwargs)

    monkeypatch.setattr(Path, "unlink", fail_one_artifact)
    REPORT._reconcile_report_transactions_sync(tmp_path, None)
    assert marker.exists()
    assert (tmp_path / f"{base}.txt").exists()

    monkeypatch.setattr(Path, "unlink", original_unlink)
    REPORT._reconcile_report_transactions_sync(tmp_path, None)
    assert not marker.exists()
    assert not list(tmp_path.glob(f"{base}*"))


def test_focused_prompt_reconciliation_retains_marker_when_prompt_cleanup_fails(tmp_path, monkeypatch):
    prompt = "focused_repair_mqtt_20261115T120000000000Z.md"
    path = tmp_path / prompt
    path.write_text("orphan prompt", encoding="utf-8")
    marker = tmp_path / f".{prompt}.pending"
    marker.touch()
    original_unlink = Path.unlink

    def fail_prompt(path, *args, **kwargs):
        if path.name == prompt:
            raise OSError("simulated temporary filesystem failure")
        return original_unlink(path, *args, **kwargs)

    monkeypatch.setattr(Path, "unlink", fail_prompt)
    REPORT._reconcile_focused_prompt_transactions_sync(tmp_path, set())
    assert path.exists()
    assert marker.exists()

    monkeypatch.setattr(Path, "unlink", original_unlink)
    REPORT._reconcile_focused_prompt_transactions_sync(tmp_path, set())
    assert not path.exists()
    assert not marker.exists()



def test_cancelled_report_cleanup_retains_marker_when_artifact_removal_fails(tmp_path, monkeypatch):
    base = "health_report_cancelled_cleanup"
    _make_report_artifacts(tmp_path, base)
    marker = tmp_path / f".{base}.pending"
    marker.touch()
    original_unlink = Path.unlink

    def fail_zip(path, *args, **kwargs):
        if path.name == f"{base}.zip":
            raise OSError("simulated cleanup failure")
        return original_unlink(path, *args, **kwargs)

    monkeypatch.setattr(Path, "unlink", fail_zip)
    REPORT._remove_report_artifacts_sync(str(tmp_path / f"{base}.zip"))
    assert marker.exists()
    assert (tmp_path / f"{base}.zip").exists()

    monkeypatch.setattr(Path, "unlink", original_unlink)
    REPORT._remove_report_artifacts_sync(str(tmp_path / f"{base}.zip"))
    assert not marker.exists()
    assert not list(tmp_path.glob(f"{base}*"))


def test_cancelled_focused_prompt_cleanup_retains_marker_when_removal_fails(tmp_path, monkeypatch):
    prompt = "focused_repair_mqtt_cancelled_cleanup.md"
    path = tmp_path / prompt
    path.write_text("prompt", encoding="utf-8")
    marker = tmp_path / f".{prompt}.pending"
    marker.touch()
    original_unlink = Path.unlink

    def fail_prompt(candidate, *args, **kwargs):
        if candidate.name == prompt:
            raise OSError("simulated cleanup failure")
        return original_unlink(candidate, *args, **kwargs)

    monkeypatch.setattr(Path, "unlink", fail_prompt)
    REPORT._remove_focused_prompt_artifacts_sync(str(path))
    assert path.exists()
    assert marker.exists()

    monkeypatch.setattr(Path, "unlink", original_unlink)
    REPORT._remove_focused_prompt_artifacts_sync(str(path))
    assert not path.exists()
    assert not marker.exists()


def test_retention_keeps_canonical_zip_when_sidecar_cleanup_fails(tmp_path, monkeypatch):
    import os
    import time

    base = "health_report_20200101T000000000000Z"
    _make_report_artifacts(tmp_path, base)
    complete = tmp_path / f".{base}.complete"
    complete.touch()
    old_time = time.time() - 400 * 24 * 60 * 60
    for artifact in tmp_path.glob(f"{base}*"):
        os.utime(artifact, (old_time, old_time))

    original_unlink = Path.unlink

    def fail_prompt(path, *args, **kwargs):
        if path.name == f"{base}_ai_repair_prompt.md":
            raise OSError("simulated sidecar cleanup failure")
        return original_unlink(path, *args, **kwargs)

    monkeypatch.setattr(Path, "unlink", fail_prompt)
    _write_report(REPORT, tmp_path, retention_days=90)

    # The canonical ZIP remains discoverable, allowing the next retention
    # pass to retry the partially completed deletion.
    assert (tmp_path / f"{base}.zip").exists()
    assert (tmp_path / f"{base}_ai_repair_prompt.md").exists()

    monkeypatch.setattr(Path, "unlink", original_unlink)
    _write_report(REPORT, tmp_path, retention_days=90)

    assert not list(tmp_path.glob(f"{base}*"))
    assert not complete.exists()


def test_reconcile_removes_stale_completion_marker_when_canonical_zip_is_missing(tmp_path):
    base = "health_report_20261115T120000000000Z"
    marker = tmp_path / f".{base}.complete"
    marker.touch()
    (tmp_path / f"{base}.json").write_text("orphan metadata", encoding="utf-8")

    REPORT._reconcile_report_transactions_sync(tmp_path, str(tmp_path / f"{base}.zip"))

    assert not marker.exists()
    assert not (tmp_path / f"{base}.json").exists()


def test_reconcile_preserves_completion_marker_when_orphan_cleanup_fails(tmp_path, monkeypatch):
    base = "health_report_20261115T120000000000Z"
    marker = tmp_path / f".{base}.complete"
    marker.touch()
    orphan = tmp_path / f"{base}.txt"
    orphan.write_text("orphan summary", encoding="utf-8")
    original_unlink = Path.unlink

    def fail_orphan(path, *args, **kwargs):
        if path.name == orphan.name:
            raise OSError("simulated temporary filesystem failure")
        return original_unlink(path, *args, **kwargs)

    monkeypatch.setattr(Path, "unlink", fail_orphan)
    REPORT._reconcile_report_transactions_sync(tmp_path, None)
    assert marker.exists()
    assert orphan.exists()

    monkeypatch.setattr(Path, "unlink", original_unlink)
    REPORT._reconcile_report_transactions_sync(tmp_path, None)
    assert not marker.exists()
    assert not orphan.exists()


def test_reconcile_keeps_completion_marker_when_canonical_zip_exists(tmp_path):
    base = "health_report_20261115T120000000000Z"
    archive = tmp_path / f"{base}.zip"
    archive.write_text("canonical report", encoding="utf-8")
    marker = tmp_path / f".{base}.complete"
    marker.touch()

    REPORT._reconcile_report_transactions_sync(tmp_path, None)

    assert archive.exists()
    assert marker.exists()



def test_report_summary_uses_real_line_breaks_and_matches_zip_copy(tmp_path):
    report_path = _write_report(REPORT, tmp_path)
    summary_path = Path(report_path).with_suffix(".txt")
    summary = summary_path.read_text(encoding="utf-8")

    assert "\n" in summary
    assert "\\n" not in summary
    assert summary.startswith("Home Assistant Health Manager report\n")
    with REPORT.zipfile.ZipFile(report_path) as archive:
        assert archive.read("summary.txt").decode("utf-8") == summary



class _FailingReportStore:
    async def async_save(self, _schedule):
        raise OSError("simulated Home Assistant Store save failure")


class _SuccessfulReportStore:
    def __init__(self):
        self.saved = None

    async def async_save(self, schedule):
        self.saved = schedule


def _fake_hass(directory):
    return types.SimpleNamespace(
        config=types.SimpleNamespace(path=lambda _value: str(directory))
    )


def test_store_save_failure_immediately_reconciles_uncommitted_report(tmp_path):
    previous_path = _write_report(REPORT, tmp_path)
    REPORT._commit_report_sync(tmp_path, previous_path)
    new_path = _write_report(REPORT, tmp_path)
    new_base = Path(new_path).stem

    async def run():
        try:
            await REPORT.async_save_report_transaction(
                _fake_hass(tmp_path),
                _FailingReportStore(),
                {"last_report_path": new_path},
                previous_path,
            )
        except OSError as err:
            assert "Store save failure" in str(err)
        else:
            raise AssertionError("expected Store save failure")

    asyncio.run(run())

    assert Path(previous_path).exists()
    assert Path(previous_path).with_name(f".{Path(previous_path).stem}.complete").exists()
    assert not list(tmp_path.glob(f"{new_base}*"))
    assert not (tmp_path / f".{new_base}.pending").exists()
    assert not (tmp_path / f".{new_base}.complete").exists()


def test_store_save_success_keeps_report_for_commit_step(tmp_path):
    path = _write_report(REPORT, tmp_path)
    store = _SuccessfulReportStore()
    schedule = {"last_report_path": path, "report_count": 1}

    asyncio.run(REPORT.async_save_report_transaction(
        _fake_hass(tmp_path), store, schedule, None
    ))

    assert store.saved == schedule
    assert Path(path).exists()
    assert Path(path).with_name(f".{Path(path).stem}.pending").exists()


def test_store_save_failure_retains_pending_marker_when_cleanup_is_incomplete(tmp_path, monkeypatch):
    path = _write_report(REPORT, tmp_path)
    base = Path(path).stem
    original_unlink = Path.unlink

    def fail_one_artifact(candidate, *args, **kwargs):
        if candidate.name == f"{base}.txt":
            raise OSError("simulated cleanup failure")
        return original_unlink(candidate, *args, **kwargs)

    monkeypatch.setattr(Path, "unlink", fail_one_artifact)

    async def run():
        try:
            await REPORT.async_save_report_transaction(
                _fake_hass(tmp_path), _FailingReportStore(),
                {"last_report_path": path}, None
            )
        except OSError as err:
            assert "Store save failure" in str(err)
        else:
            raise AssertionError("expected Store save failure")

    asyncio.run(run())

    assert (tmp_path / f"{base}.txt").exists()
    assert (tmp_path / f".{base}.pending").exists()
    assert not (tmp_path / f".{base}.complete").exists()


class _FailingFocusedPromptStore:
    async def async_save(self, _schedule):
        raise OSError("simulated focused-prompt Store save failure")


def test_focused_prompt_store_save_failure_is_recovered_on_startup(tmp_path):
    prompt = "focused_repair_mqtt_20261115T120000000000Z.md"
    prompt_path = tmp_path / prompt
    prompt_path.write_text("uncommitted prompt", encoding="utf-8")
    (tmp_path / f".{prompt}.pending").touch()

    async def run():
        try:
            await _FailingFocusedPromptStore().async_save({
                "investigation_history": [{"plan_id": "integration_mqtt", "prompt_path": str(prompt_path)}]
            })
        except OSError as err:
            assert "focused-prompt Store save failure" in str(err)
        else:
            raise AssertionError("expected focused-prompt Store save failure")

    asyncio.run(run())
    REPORT._reconcile_focused_prompt_transactions_sync(tmp_path, set())

    assert not prompt_path.exists()
    assert not (tmp_path / f".{prompt}.pending").exists()


def test_focused_prompt_write_failure_leaves_recoverable_marker(tmp_path, monkeypatch):
    original_write_text = Path.write_text

    def fail_focused_prompt(path, data, *args, **kwargs):
        if path.name.startswith("focused_repair_"):
            raise OSError("simulated focused prompt write failure")
        return original_write_text(path, data, *args, **kwargs)

    monkeypatch.setattr(Path, "write_text", fail_focused_prompt)

    try:
        REPORT._write_focused_prompt_sync(
            tmp_path, "mqtt", "20261115T120000000000Z", "prompt", 90, set()
        )
    except OSError as err:
        assert "focused prompt write failure" in str(err)
    else:
        raise AssertionError("expected focused prompt write failure")

    markers = list(tmp_path.glob(".focused_repair_*.md.pending"))
    assert len(markers) == 1
    assert not list(tmp_path.glob("focused_repair_*.md"))

    monkeypatch.setattr(Path, "write_text", original_write_text)
    REPORT._reconcile_focused_prompt_transactions_sync(tmp_path, set())
    assert not markers[0].exists()


def test_focused_prompt_commit_marker_failure_is_recovered_without_losing_committed_file(tmp_path, monkeypatch):
    prompt = "focused_repair_mqtt_20261115T120000000000Z.md"
    prompt_path = tmp_path / prompt
    prompt_path.write_text("durably recorded prompt", encoding="utf-8")
    marker = tmp_path / f".{prompt}.pending"
    marker.touch()
    original_unlink = Path.unlink

    def fail_marker(path, *args, **kwargs):
        if path.name == marker.name:
            raise OSError("simulated marker cleanup failure")
        return original_unlink(path, *args, **kwargs)

    monkeypatch.setattr(Path, "unlink", fail_marker)

    async def run():
        try:
            await REPORT.async_commit_focused_prompt(_fake_hass(tmp_path), str(prompt_path))
        except OSError as err:
            assert "marker cleanup failure" in str(err)
        else:
            raise AssertionError("expected marker cleanup failure")

    asyncio.run(run())
    assert prompt_path.exists()
    assert marker.exists()

    monkeypatch.setattr(Path, "unlink", original_unlink)
    REPORT._reconcile_focused_prompt_transactions_sync(tmp_path, {prompt})
    assert prompt_path.read_text(encoding="utf-8") == "durably recorded prompt"
    assert not marker.exists()
