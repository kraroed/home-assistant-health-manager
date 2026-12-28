# Current project status

**Last reconciled:** 2026-12-27 (live GitHub reconciliation; UTC date for PR creation is 2026-12-28)  
**Status rule:** This document distinguishes repository/CI evidence from user-reported live installation results. Recheck live GitHub state at every continuation.

## User-confirmed live environment
- Home Assistant OS installation.
- Core and Supervisor: `2026.12.0`; OS: `18.5` (last user-reported platform values).
- Integration: `0.1.0-beta.18` installed (user-reported).
- Lovelace card: `0.1.0-beta.27` installed via Marketplace (user-reported).
- Card regression checks previously confirmed by the user: Overview, Unavailable, Unknown, Integrations, Investigations, and History tabs render; scrolling bounce-to-top issue is fixed.
- Overview showed Core, Supervisor, and OS up to date.
- Live diagnostic details have exceeded the Recorder attribute budget. The integration reports full details preserved in a locally generated, verified ZIP report; the card must not infer preservation from a path alone.

## Integration repository
- Repository: https://github.com/kraroed/home-assistant-health-manager
- Default branch: `main`
- Main HEAD observed 2026-12-27: `ed2d3f928cd795ff337ff548910085b809487631` — “Fix update entity domain detection (#23)”.
- Existing docs include README, `docs/ARCHITECTURE.md`, `docs/DASHBOARD.md`, and `docs/HA_OS_TEST_CHECKLIST.md`.
- The README and older HA OS checklist contain historical beta.15 references. They must be refreshed against current tags and user-installed beta.18 before treating them as current release instructions.
- Current branch created for this handbook: `docs/project-handbook`. Handbook changes are not yet merged.

## Card repository
- Repository: https://github.com/kraroed/lovelace-home-assistant-health-manager-card
- Default branch: `main`
- Main HEAD observed 2026-12-27: `518078d05f508bfd091e2de52394844aa8c4fcc3` — “Prepare beta.27 card release version”.
- User-confirmed installed card version: `0.1.0-beta.27`.
- Current History source reads retained availability events; diagnostic report verification is shown in Overview.
- Open PR #22: https://github.com/kraroed/lovelace-home-assistant-health-manager-card/pull/22
  - Title: “Make availability history events expandable”.
  - Branch: `fix/expand-availability-history-events`.
  - Head: `47c2434f19454e5d32d5b0fc3493c480d047c616`.
  - Base: `main`; open, not merged, not draft at last check.
  - Two workflow runs for the PR head completed successfully: run 47938269344 (push) and 47938306446 (pull_request). The card workflow checks JavaScript syntax, Node tests, HACS metadata, and HACS plugin validation.
  - Change makes event rows expandable, showing explanation, recorded timestamp, and affected entity IDs. It changes presentation only; integration event collection and report verification are unchanged.
  - No merge or release has been performed. User approval remains required.

## Known live integration observations (historical snapshot; refresh before relying on counts)
- Last diagnostic report referenced: `health_report_20261205T230028641376Z.zip`, size 43,674 bytes, verified.
- At that snapshot: 120 active issues; 97 unavailable; 187 unknown, 23 actionable unknown; 87 config entries; 100% collection coverage; trend stable; 20 classification reviews due. Counts change over time and are not targets.
- Recorder overflow: `diagnostic_details` was 22,148 bytes against a 12,000-byte budget; overflow keys included platform updates and diagnostic history. Full details were reported preserved in the verified report archive.
- Classification counts at that snapshot: expected 12, actionable 1, seasonal 10, setup_in_progress 2. Preserve classifications; do not reinterpret without user approval.

## Documentation PRs — live reconciliation 2026-12-27
- Integration handbook PR #24: https://github.com/kraroed/home-assistant-health-manager/pull/24 — open, unmerged; branch `docs/project-handbook`; head `145e355978b5c40eac1bc85779367ca731760c27`; base `main` at `ed2d3f928cd795ff337ff548910085b809487631`. Push run `52231116481` and pull_request run `52231121684` both completed successfully on this exact head.
- Card handbook PR #23: https://github.com/kraroed/lovelace-home-assistant-health-manager-card/pull/23 — open, unmerged; branch `docs/project-handbook-links`; head `d584cc6c3edef15a17363a2638db6f891373e656`; base `main` at `518078d05f508bfd091e2de52394844aa8c4fcc3`. Push run `52231599166` and pull_request run `52231603830` both completed successfully on this exact head.
- Card History expansion PR #22: https://github.com/kraroed/lovelace-home-assistant-health-manager-card/pull/22 — open, unmerged; branch `fix/expand-availability-history-events`; head `47c2434f19454e5d32d5b0fc3493c480d047c616`; base `main` at `518078d05f508bfd091e2de52394844aa8c4fcc3`. Push run `47938269344` and pull_request run `47938306446` both completed successfully on this exact head. These runs predate any future test additions and do not validate changes made afterward.

## Active consistency audit — confirmed findings
- Integration README and `docs/HA_OS_TEST_CHECKLIST.md` still describe beta.15 as the current controlled candidate; current published/last user-reported installed integration is beta.18. Preserve beta.15 test results as historical evidence and establish a beta.18 validation baseline.
- The beta.18 tag resolves to `ed2d3f928cd795ff337ff548910085b809487631`, but the manifest in that tag declares `0.1.0-beta.16`. Do not rewrite the published tag; correct the manifest in a future separately approved release and add a version/tag consistency check.
- Sensor source names the report-verification entity “Diagnostic Report Verification” with `_attr_has_entity_name = True`; the card default `sensor.diagnostic_report_verification` is consistent with the friendly name. The Health Overview `detail_entities` attribute currently lists `sensor.report_verification`, which appears inconsistent and needs correction. Confirm the actual entity registry in the user's HA before changing any live configuration.
- The HA OS checklist's static entity inventory (31 sensors, 7 selects, 2 text entities, 2 buttons) is stale against current source. Recount and document statically declared entities separately from dynamically created detail-page sensors.
- Integration README's “Entity ID to Classify” wording is stale; current text entity is plural and accepts comma-separated IDs.
- Card README says the History event list requires the dedicated history sensor, but the card has a paginated overview-attribute fallback. An empty-but-present history sensor currently prevents fallback because an empty array is truthy; decide and test the intended precedence.
- PR #22 adds expandable native `details` markup but has no focused tests for expansion, event explanations, one-open-at-a-time behavior, or malformed/empty event data. Existing passing CI applies only to its current head above.
- PR #23 links handbook files proposed by PR #24 on integration `main`; preserve merge order #24 before #23 if both are approved, or change links to a stable location.

## Current next action
Continue the consistency audit and make focused, reviewable corrections on the existing PR branches. Reconcile source-derived entity IDs before editing references; refresh README and HA OS checklist release guidance and inventory; fix the incorrect `detail_entities` ID; update card History fallback behavior/documentation and add tests to PR #22 or a focused follow-up; add a future-release manifest consistency check. Keep PRs open and unmerged. Do not publish or merge without explicit user approval. Record exact commit and CI evidence after each change, and keep live Home Assistant checks separate from CI.

