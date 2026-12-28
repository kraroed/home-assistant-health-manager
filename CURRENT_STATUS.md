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

## Pull requests — live reconciliation 2026-12-27

### Integration repository
- Main HEAD: `ed2d3f928cd795ff337ff548910085b809487631`.
- Handbook/documentation PR #24: https://github.com/kraroed/home-assistant-health-manager/pull/24 — open, unmerged; branch `docs/project-handbook`; current head before this status refresh `459fd8594e4f822cc72b89640043ff95698140c9`. The immediately preceding content head `1019442e08d91898148f4155aed890329db5c87e` passed push run `52234321166` and pull_request run `52234326225`. Recheck CI for the new status commit.
- Release-tag guard PR #25: https://github.com/kraroed/home-assistant-health-manager/pull/25 — open, draft, unmerged; branch `chore/release-tag-version-guard`; head `75fee6a2e71811a48793dbd89958aa36283c6580`. Push run `52233205108` and pull_request run `52233211027` passed on this exact head.
- Report-verification detail entity fix PR #26: https://github.com/kraroed/home-assistant-health-manager/pull/26 — open, draft, unmerged; branch `fix/report-verification-detail-entity-id`; head `fcc762136c9dc6d04ffb716b354c0793bea0f561`. Push run `52233441492` and pull_request run `52233455493` passed on this exact head.
- Bulk classification service description PR #27: https://github.com/kraroed/home-assistant-health-manager/pull/27 — open, draft, unmerged; branch `docs/multi-entity-service-description`; head `490ba87c42b90481ea81453a0ac2df904f05faa4`. Push run `52233785696` and pull_request run `52233791252` passed on this exact head.

### Card repository
- Main HEAD: `518078d05f508bfd091e2de52394844aa8c4fcc3`.
- Handbook PR #23: https://github.com/kraroed/lovelace-home-assistant-health-manager-card/pull/23 — open, unmerged; branch `docs/project-handbook-links`; current head before this status refresh `7a8e50bd551d14fe2209dafac037e5db8e8440a9`. Push run `52234435328` was in progress and pull_request run `52234441198` was queued at this reconciliation.
- History expansion/fallback PR #22: https://github.com/kraroed/lovelace-home-assistant-health-manager-card/pull/22 — open, unmerged; branch `fix/expand-availability-history-events`; current head `62c44c005a757a0487f4b9517d53ee409216e2b0`. Push run `52234257417` and pull_request run `52234263612` passed on this exact head. Tests cover current event actions, explanations, malformed data, fallback behavior, grouped expansion, and stable expanded-event identity across redraws. Live phone behavior remains untested.

PR #23 links to handbook files proposed by PR #24 on integration `main`; preserve merge order #24 before #23 if both are approved. All PRs remain open and unmerged. Do not merge or publish without explicit user approval.

## Active consistency audit — confirmed findings
- Integration README and `docs/HA_OS_TEST_CHECKLIST.md` still describe beta.15 as the current controlled candidate; current published/last user-reported installed integration is beta.18. Preserve beta.15 test results as historical evidence and establish a beta.18 validation baseline.
- The beta.18 tag resolves to `ed2d3f928cd795ff337ff548910085b809487631`, but the manifest in that tag declares `0.1.0-beta.16`. Do not rewrite the published tag; correct the manifest in a future separately approved release and add a version/tag consistency check.
- The user confirmed the actual report-verification entity ID `sensor.diagnostic_report_verification` in the HA entity registry on 2026-12-05. Integration README and HA OS checklist references are corrected in PR #24. The Health Overview `detail_entities` value is corrected with a regression test in PR #26; both CI runs passed on its exact head.
- The HA OS checklist's old inventory (31 sensors, 7 selects, 2 text entities, 2 buttons) was stale. PR #24 now records 50 ordinary sensors plus 10 fixed repair-plan page sensors (60 statically declared sensors total), 11 selects, 4 text entities, 4 buttons, and additional dynamic detail-page sensors.
- Integration README now uses the actual plural native control name `Entity IDs to Classify (comma-separated)`, documents unavailable-investigation controls/services, and states explicit collection limits. It distinguishes beta.18 current baseline from historical beta.15 testing.
- Architecture documentation now describes the narrow update-entity attribute allowlist, registry association, and 100-update-entity cap instead of claiming that entity attributes are never read.
- The user confirmed `sensor.diagnostic_report_verification` on 2026-12-05. README/checklist references are corrected in PR #24; the Health Overview detail reference is corrected with a regression test in PR #26, whose CI passed.
- Card README in PR #23 now describes the Health Overview primary entity, supporting detail/page entities, History fallback, and both HACS and Marketplace installation.
- PR #22 uses the integration's current `became_unavailable` action, handles malformed records, falls back when the history sensor is absent/empty, and preserves expansion by event identity across redraws. Both CI runs passed on its exact head. Live phone interaction remains untested.
- PR #27 corrects the service metadata description that incorrectly described bulk classification as single-entity only; both CI runs passed on its exact head.
- PR #23 links handbook files proposed by PR #24 on integration `main`; preserve merge order #24 before #23 if both are approved, or change links to a stable location.

## Current next action
Reconcile CI for the newest status/documentation commits on PR #24 and PR #23. PR #22, #25, #26, and #27 have passing CI on their recorded heads. Continue any remaining contract/documentation review, then obtain explicit user decisions before merging. The beta.18 live regression pass remains pending; card PR #22 also requires a separately approved release and live phone test. Keep all PRs open and unmerged; do not publish or merge without explicit user approval.

