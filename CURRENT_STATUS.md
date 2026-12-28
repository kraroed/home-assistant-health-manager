# Current project status

**Last reconciled:** 2026-12-27 (GitHub Actions/commit timestamps for the latest continuation show 2026-12-28 UTC). Recheck live GitHub before relying on this snapshot.

## Evidence and safety rules
- Repository code, automated tests, exact-commit CI, published releases, installed versions, and user-confirmed live behavior are separate evidence sources.
- All active PRs remain open and unmerged. No release has been published as part of this audit. Do not merge or release without the user's explicit approval.
- Preserve local-only diagnostics, read-only collection, best-effort redaction, and explicit approval gates. No telemetry, cloud processing, automatic repair, configuration mutation, restart, entity deletion, device control, or automatic dismissal/reclassification.

## User-confirmed live environment
- Home Assistant OS installation.
- Last reported Core and Supervisor: `2026.12.0`; OS: `18.5`.
- Integration `0.1.0-beta.18` installed (last user-reported version).
- Lovelace card `0.1.0-beta.27` installed through Marketplace (last user-reported version).
- User previously confirmed all six card views render and the prior scroll bounce-to-top issue is fixed.
- Overview showed Core, Supervisor, and OS up to date.
- History displayed availability events; tapping an event did not yet expand it in the installed beta.27.
- Report verification and Recorder-overflow preservation were previously exercised in the live installation. A new beta.18 regression pass has not been recorded.
- Last historical report snapshot: `health_report_20261205T230028641376Z.zip`, 43,674 bytes, verified. At that snapshot: 120 active issues; 97 unavailable; 187 unknown (23 actionable); 87 config entries; 100% coverage; stable trend; 20 reviews due. These counts are historical and must be refreshed before relying on them.
- At that snapshot, `diagnostic_details` was 22,148 bytes against a 12,000-byte Recorder attribute budget. Full details were reported preserved in the verified ZIP archive. Existing classifications were expected 12, actionable 1, seasonal 10, setup_in_progress 2; do not reinterpret user classifications without approval.

## Integration repository
- Repository: https://github.com/kraroed/home-assistant-health-manager
- Main HEAD: `ed2d3f928cd795ff337ff548910085b809487631`.
- Main-branch push CI run `47755712309` passed on that exact commit. Run `52230239879` was a push on `docs/project-handbook` at the same base commit, not a main-branch run.
- Published release: `0.1.0-beta.18`, published 2026-12-07. Tag `0.1.0-beta.18` points directly to `ed2d3f928cd795ff337ff548910085b809487631`.
- **Release inconsistency:** that tag's `custom_components/home_assistant_health_manager/manifest.json` declares `0.1.0-beta.16`. Do not rewrite the published tag. Correct the manifest in the next separately approved release.
- Historical beta tags beta.15, beta.16, and beta.17 used a leading `v`; beta.18 does not. PR #25 adds an exact tag-name/manifest-version check for future tag pushes, thereby standardizing future tags to the manifest version without a prefix.
- Main README and checklist remain old until the documentation PR is merged. The `docs/project-handbook` branch has updated beta.18 references, corrected publication date (2026-12-07), handbook index, collection limits, unavailable-investigation documentation, and current entity inventory.

## Card repository
- Repository: https://github.com/kraroed/lovelace-home-assistant-health-manager-card
- Main HEAD: `518078d05f508bfd091e2de52394844aa8c4fcc3`.
- Main-branch push CI run `47759869142` passed on that exact commit. Run `52230321746` was a push on `docs/project-handbook-links` at the same base commit, not a main-branch run.
- Published release: `0.1.0-beta.27`, published 2026-12-07; tag points to `518078d05f508bfd091e2de52394844aa8c4fcc3`.
- The card's main README remains older until PR #23 is merged. Its handbook branch now documents Marketplace/HACS installation, Health Overview supporting detail/page data, and History event fallback in both the view summary and detailed notes.

## Active pull requests — live reconciliation

### Integration
- PR #24 — [Add living project handbook and continuation workflow](https://github.com/kraroed/home-assistant-health-manager/pull/24), branch `docs/project-handbook`, open/unmerged/not draft. Content head before this status refresh was `c8644ed9bf201adaecad6b3902fe06b0479524f0`; push run `52240440540` and pull_request run `52240446741` both passed. This status-file update creates a new PR #24 head; recheck its exact-head CI before merge.
- PR #25 — [Validate release tag against integration manifest version](https://github.com/kraroed/home-assistant-health-manager/pull/25), branch `chore/release-tag-version-guard`, open/draft/unmerged. Head `5fbed3f35984f1d9933947678376b76bdfed2bd4`; push run `52236046150` and pull_request run `52236053241` passed. The comparison is extracted into a unit-tested helper; tests cover exact matches, mismatches, missing values, and leading-`v` mismatch.
- PR #26 — [Align Health Overview report verification detail entity ID](https://github.com/kraroed/home-assistant-health-manager/pull/26), branch `fix/report-verification-detail-entity-id`, open/draft/unmerged. Head `fcc762136c9dc6d04ffb716b354c0793bea0f561`; push run `52233441492` and pull_request run `52233455493` passed.
- PR #27 — [Clarify bulk classification service description](https://github.com/kraroed/home-assistant-health-manager/pull/27), branch `docs/multi-entity-service-description`, open/draft/unmerged. Head `490ba87c42b90481ea81453a0ac2df904f05faa4`; push run `52233785696` and pull_request run `52233791252` passed.
- PR #28 — [Clarify availability history event-list and storage limits](https://github.com/kraroed/home-assistant-health-manager/pull/28), branch `fix/availability-history-event-limits`, open/draft/unmerged. Latest head `41f8ad1464d012646a72a32bbce63cdd1bf808f0`; push run `52245070267` and pull_request run `52245073049` passed. Adds explicit 100-event list/1,000-event storage metadata, preserves `retained_limit` as a legacy alias, centralizes `EVENT_LIST_LIMIT`, and preserves the newest 1,000 valid events despite malformed tail records.

### Card
- PR #22 — [Make availability history events expandable](https://github.com/kraroed/lovelace-home-assistant-health-manager-card/pull/22), branch `fix/expand-availability-history-events`, open/unmerged/not draft. Latest head `c04f93edc9259e795cad10ab73252d0a5bc4b4ce`; push run `52239688736` and pull_request run `52239695675` passed. It uses the real `became_unavailable` action, handles malformed events, falls back to actual paginated Health Overview events when the dedicated sensor is absent/empty, preserves expansion by event identity, and explains all six availability actions plus investigation start and all five investigation status actions. Live phone behavior is not yet tested.
- PR #23 — [Add card project status and development documentation](https://github.com/kraroed/lovelace-home-assistant-health-manager-card/pull/23), branch `docs/project-handbook-links`, open/unmerged/not draft. Latest reconciled head `501cb2fc101f0520af0838f7538fc4c7c3d15bdf`; push run `52240156468` and pull_request run `52240163898` passed.

If the related changes are approved, merge integration PR #26 before integration handbook PR #24 because PR #26 fixes the Health Overview `detail_entities` reference that PR #24 documents. Merge PR #24 before card handbook PR #23 because PR #23 links to files introduced by PR #24. Merge card History PR #22 before card handbook PR #23 because the README explicitly marks its empty-array fallback and expandable details as pending PR #22. PR #22 is independent of integration PRs #24 and #26, so it may be merged before or after them as long as it precedes PR #23. Preferred sequence: #26, #24, #22, #23. Each merge requires separate explicit user approval.

## Confirmed consistency-audit corrections
- Integration README/HA OS checklist distinguish beta.18 current baseline from historical beta.15 evidence. A fresh beta.18 regression pass remains pending.
- Integration README now records beta.18 publication date as 2026-12-07; 2026-12-27 is the handbook status snapshot date, not the release date.
- The user confirmed the actual report-verification entity ID on 2026-12-05: `sensor.diagnostic_report_verification`. PR #24 documentation references are corrected; PR #26 fixes the Health Overview detail entity reference with regression coverage.
- Current source inventory: 50 literal named sensor tuples (including Health Status and Health Overview) plus 10 generated repair-plan page sensors = 60 fixed sensor entities (59 excluding the primary Health Overview sensor); 11 selects; 4 text entities; 4 buttons. Additional paginated detail-page sensors are dynamic. HA OS checklist lists the 11 select names and all four text/button names.
- Integration README documents the actual plural control name `Entity IDs to Classify (comma-separated)`, collection caps, and unavailable-investigation controls/services.
- Architecture documentation describes the bounded update-entity attribute allowlist, registry association, and 100-entity cap.
- Removed unrelated ArcGIS wording accidentally carried into the Home Assistant project scope.
- Card README now distinguishes published beta.27 behavior (fallback when the dedicated History sensor is unavailable) from PR #22's pending empty-array fallback and expandable event details. PR #23's merge dependency therefore includes PR #22 as well as integration PR #24.
- Availability history stores up to 1,000 events locally while the dedicated sensor and Health Overview expose the latest 100; the sensor state is the total retained count. PR #28 clarifies the metadata, PR #22 labels the card count as total and explains the visible 100-event window, and PR #23 documents the distinction.
- PR #22 History UI helper now describes the dedicated history sensor as an alternate source when no Health Overview events are available; tests cover the empty state and reconstruct actual paginated fallback events from detail-page sensor attributes.
- HA OS checklist's future release gate is no longer hard-coded to beta.16; it now requires exact manifest/tag equality and refers to the current card report-verification release rather than obsolete card PR #1. PR #25 now tests the release guard helper in ordinary PR CI.
- README privacy wording now matches the collector and architecture: no wholesale entity-attribute collection, but a bounded allowlist of update-entity metadata fields is read from at most 100 update entities; entity-registry metadata is used for provider association. The earlier blanket statement that no entity attributes are read was too broad and has been corrected. `AGENTS.md` now distinguishes raw attribute values (never copy into docs/tests) from documented field names and bounded collection rules. README also clarifies that Recorder database/history queries are outside collection scope.
- Persistence audit correction: `normalize_availability_data` previously sliced the last 1,000 raw event entries before validation, so malformed tail records could evict older valid events. PR #28 now scans newest-first, skips invalid entries, retains the newest 1,000 valid events, and restores chronological append order; a regression test covers the malformed-tail case.
- AI prompt privacy wording is aligned with `repair_prompt.py` and its tests: raw logs, entity IDs, config-entry IDs/titles, and configuration contents are excluded; bounded update-entity titles, release summaries, and finding titles may be included after best-effort redaction. Manual review before sharing remains required.
- The HA OS checklist's historical beta.15 section no longer contradicts its checked installation/restart results: it records the reported successful install and narrow startup regression check while leaving the unrecorded pre-release toggle and broader log review open. Beta.18 live regression remains pending.
- README and architecture now distinguish read-only access to Home Assistant's configuration/entities/devices from the integration's explicit local writes (reports, persisted observation/history, user-managed classification/investigation metadata, and focused prompt files). The HA OS test checklist now uses the same precise boundary instead of the ambiguous blanket 'read-only' statement.
- New dashboard documentation audit finding: `docs/DASHBOARD.md` uses several legacy-prefixed entity IDs (`sensor.home_assistant_health_manager_selected_investigation`, `sensor.home_assistant_health_manager_repair_investigations`, several prefixed select IDs, and prefixed classification text/button IDs) that do not derive from current source friendly names. These may be preserved entity-registry IDs from earlier releases; do not rename the examples until the live HA entity registry is checked.
- Additional dashboard data-contract inconsistency corrected: the template previously requested unavailable investigation groups from `sensor.health_overview` and integration attention-domain records from `sensor.health_status`, but those compact summary sensors do not expose those collections. The dashboard now reads groups from `sensor.unavailable_details` and attention records from `sensor.integration_details` → `integration_inventory.attention_domains`. `docs/ARCHITECTURE.md` now records this ownership contract. Live entity-registry IDs remain unverified. The dashboard also detects explicit Recorder-overflow markers and unknown/unavailable detail sensors, warning rather than showing a false empty state; the architecture docs now describe this consumer rule.
- Integration issue #7 (report-file verification) remains open even though main contains ZIP integrity/member/schema verification, the `Diagnostic Report Verification` sensor, and tests for verified, missing, invalid-path, incomplete, corrupt, invalid-JSON, directory, and permission-error cases. Its remaining status is live acceptance validation; do not close until beta.18 confirms the exact report path, size, modification time, existence/readability, and truthful overflow status in the user's installation.
- Task checklist now distinguishes completed code/docs/test work from pending exact-head CI and live HA OS/card validation.
- CI maintenance follow-up: integration runs emit Node 20 deprecation warnings for `actions/checkout@v4` and `actions/setup-python@v5`; the card workflow also uses `actions/checkout@v4` and `actions/setup-node@v4`. Current upstream majors checked 2026-12-28 (`checkout@v7.0.1`, `setup-python@v7.1.0`, `setup-node@v7.2.0`) use Node 24 runtimes. Tracked as non-blocking workflow maintenance; no action versions changed in this audit.

## Remaining work and gates
1. Reconcile the new PR #24 head after this status refresh; PR #22, PR #23, and PR #28 pass both push and pull_request workflows. Never infer a pass from an earlier head.
2. If approved, merge integration PR #26 before PR #24 so the source `detail_entities` reference matches the entity ID documented by PR #24; then merge PR #24 before card handbook PR #23. Merge card History PR #22 before PR #23 so the README describes implemented rather than pending behavior. This is dependency guidance only, not authorization.
3. Continue cross-repository schema and UI consistency review, including real event examples and the card's live History interaction after a separately approved release.
4. Complete a fresh beta.18 HA OS regression pass with a current backup, platform versions, startup-log review, report verification, privacy review, classification/investigation workflows, and ordinary restart checks.
5. Correct the manifest version in a future release candidate only after explicit approval; keep published beta.18 immutable.
6. Obtain separate explicit approval before any merge and before any release/publication.

- Dashboard-control audit finding and correction: the Apply Entity Classification button always used the create-only bulk coordinator path, preventing edits to existing saved classifications. The review selector also left an earlier multi-entity target list intact, risking stale targets. Integration PR #29 routes one-entity edits through the single-record update method, synchronizes the selected target list, clears it on removal, preserves create-only protection for bulk operations, adds behavioral regression tests, and documents the distinction. Current PR #29 head is `08e480ef9e504a668adef3a7a6226d37b33eb1c1`; Python syntax/unit-test job has completed successfully, while hassfest and HACS validation are not yet complete. Live HA dashboard validation remains outstanding.
