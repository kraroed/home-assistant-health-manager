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

## Documentation PRs opened 2026-12-28
- Integration handbook PR #24: https://github.com/kraroed/home-assistant-health-manager/pull/24 — open, unmerged; docs branch head `48dccb7c835cd2c124635a7f35b25f9f49b739c0`. Latest push workflow run `52230902434` completed successfully on this exact head.
- Card handbook PR #23: https://github.com/kraroed/lovelace-home-assistant-health-manager-card/pull/23 — open, unmerged; docs branch head `3f02297471d47ee33cf77501d9762a5e485cb159`. Pull-request workflow run `52230361913` completed successfully.

## Current next action
Review documentation PRs #24 and #23. PR #23 latest-head CI passed; PR #24's earlier handbook commit passed, but the latest status-only follow-up commit has no reported CI run yet. PR #23 links to handbook files proposed by PR #24 on the integration repository's `main` branch, so merge PR #24 before PR #23 if both are approved, or revise the links to avoid a temporary broken-link window. Do not merge either without the user's explicit approval. Continue PR #22 review separately and wait for the user's explicit merge approval. After merge approval and merge, prepare a beta release only with separate explicit approval, then ask the user to update through Marketplace and test event expansion on the live History tab. Update this status file with exact merge/release/test evidence.
