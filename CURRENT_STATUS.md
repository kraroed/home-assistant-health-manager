# Current project status

**Last reconciled:** 2026-12-28. Recheck live GitHub before relying on this snapshot.

## Evidence and safety rules
- Repository code, automated tests, exact-commit CI, published releases, installed versions, and user-confirmed live behavior are separate evidence sources.
- Outstanding PRs listed below remain open and unmerged; integration PR #30 and card PR #24 have merged. The card's `v0.1.0-beta.28` release was published on 2026-12-28 and explicitly approved. No new integration release was published. Do not merge or release without the user's explicit approval.
- Preserve local-only diagnostics, read-only collection, best-effort redaction, and explicit approval gates. No telemetry, cloud processing, automatic repair, configuration mutation, restart, entity deletion, device control, or automatic dismissal/reclassification.

## User-confirmed live environment
- Home Assistant OS installation.
- Last reported Core and Supervisor: `2026.12.0`; OS: `18.5`.
- Integration `0.1.0-beta.18` installed (last user-reported version).
- Lovelace card `0.1.0-beta.28` installed through Marketplace (user-confirmed on 2026-12-28).
- User previously confirmed all six card views render and the prior scroll bounce-to-top issue is fixed.
- Overview showed Core, Supervisor, and OS up to date.
- The availability History view continues to display events; expandable event details and empty-array fallback remain pending card PR #22. The separate Repair History view was added in beta.28 and has passed targeted live dashboard validation (see below).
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
- Main HEAD: `1ffb3c03597022bcc3b67be4b64804d665d3f373` (beta.28 feature merge and release commit).
- Main-branch push CI run `47759869142` passed on that exact commit. Run `52230321746` was a push on `docs/project-handbook-links` at the same base commit, not a main-branch run.
- Published release: `v0.1.0-beta.28`, published 2026-12-28; tag points to `1ffb3c03597022bcc3b67be4b64804d665d3f373`.
- The card's main README remains older until PR #23 is merged. Its handbook branch now documents Marketplace/HACS installation, Health Overview supporting detail/page data, and History event fallback in both the view summary and detailed notes.

## Active pull requests — live reconciliation

### Integration
- PR #24 — [Add living project handbook and continuation workflow](https://github.com/kraroed/home-assistant-health-manager/pull/24), branch `docs/project-handbook`, open/unmerged/not draft. Test head `92ee40e2e419886969830a140d35437f61e47742` passed exact-head push run `52319419429` and pull_request run `52319424236`, including Python syntax/unit tests, Home Assistant hassfest, and HACS validation. The manual unavailable-control tests use lightweight HA stubs and compile production coordinator methods from AST nodes, so they are focused unit coverage rather than full HA runtime validation. Subsequent live-state documentation reconciliation is on branch head `dbb7565108b47ad09916000ae5f780b11427fcdf`; push run `52319975271` and pull_request run `52319981591` were still in progress at last check. No merge approval has been given.
- PR #25 — [Validate release tag against integration manifest version](https://github.com/kraroed/home-assistant-health-manager/pull/25), branch `chore/release-tag-version-guard`, open/draft/unmerged. Head `5fbed3f35984f1d9933947678376b76bdfed2bd4`; push run `52236046150` and pull_request run `52236053241` passed. The comparison is extracted into a unit-tested helper; tests cover exact matches, mismatches, missing values, and leading-`v` mismatch.
- PR #26 — [Align Health Overview report verification detail entity ID](https://github.com/kraroed/home-assistant-health-manager/pull/26), branch `fix/report-verification-detail-entity-id`, open/draft/unmerged. Head `fcc762136c9dc6d04ffb716b354c0793bea0f561`; push run `52233441492` and pull_request run `52233455493` passed.
- PR #27 — [Clarify bulk classification service description](https://github.com/kraroed/home-assistant-health-manager/pull/27), branch `docs/multi-entity-service-description`, open/draft/unmerged. Head `490ba87c42b90481ea81453a0ac2df904f05faa4`; push run `52233785696` and pull_request run `52233791252` passed.
- PR #28 — [Clarify availability history event-list and storage limits](https://github.com/kraroed/home-assistant-health-manager/pull/28), branch `fix/availability-history-event-limits`, open/draft/unmerged. Latest head `41f8ad1464d012646a72a32bbce63cdd1bf808f0`; push run `52245070267` and pull_request run `52245073049` passed. Adds explicit 100-event list/1,000-event storage metadata, preserves `retained_limit` as a legacy alias, centralizes `EVENT_LIST_LIMIT`, and preserves the newest 1,000 valid events despite malformed tail records.

### Card
- PR #22 — [Make availability history events expandable](https://github.com/kraroed/lovelace-home-assistant-health-manager-card/pull/22), branch `fix/expand-availability-history-events`, open/unmerged/not draft. Current head `2b9b11f285006f1f5ba3a5aa3ad12c8f1e0b6590`; exact-head push run `52243548129` and pull_request run `52243557420` passed. It uses the real `became_unavailable` action, handles malformed events, falls back to actual paginated Health Overview events when the dedicated sensor is absent/empty, preserves expansion by event identity, and explains all six availability actions plus investigation start and all five investigation status actions. Live phone behavior is not yet tested.
- PR #23 — [Add card project status and development documentation](https://github.com/kraroed/lovelace-home-assistant-health-manager-card/pull/23), branch `docs/project-handbook-links`, open/unmerged/not draft. Current head `a21472250be001fd2a1fd00e79e2954818745de4`; exact-head push run `52243410111` and pull_request run `52243416023` passed.

If the related changes are approved, merge integration PR #26 before integration handbook PR #24 because PR #26 fixes the Health Overview `detail_entities` reference that PR #24 documents. Merge PR #24 before card handbook PR #23 because PR #23 links to files introduced by PR #24. Merge card History PR #22 before card handbook PR #23 because the README explicitly marks its empty-array fallback and expandable details as pending PR #22. PR #22 is independent of integration PRs #24 and #26, so it may be merged before or after them as long as it precedes PR #23. Preferred sequence: #26, #24, #22, #23. Each merge requires separate explicit user approval.

## Confirmed consistency-audit corrections
- Integration README/HA OS checklist distinguish beta.18 current baseline from historical beta.15 evidence. A fresh beta.18 regression pass remains pending.
- Integration README now records beta.18 publication date as 2026-12-07; 2026-12-27 is the handbook status snapshot date, not the release date.
- The user confirmed the actual report-verification entity ID on 2026-12-05 and reconfirmed it in the live Home Assistant entity registry on 2026-12-28: `sensor.diagnostic_report_verification`. This closes the live registry check for this entity only. PR #24 documentation references are corrected; PR #26 fixes the Health Overview detail entity reference with regression coverage. The remaining legacy-prefixed dashboard entity IDs still require separate registry checks.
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

- Dashboard-control audit finding and correction: the Apply Entity Classification button always used the create-only bulk coordinator path, preventing edits to existing saved classifications. The review selector also left an earlier multi-entity target list intact, risking stale targets. Integration PR #29 routes one-entity edits through the single-record update method, synchronizes the selected target list, clears it on removal, preserves create-only protection for bulk operations, adds behavioral regression tests, and documents the distinction. Exact PR #29 head `08e480ef9e504a668adef3a7a6226d37b33eb1c1` passed push CI run `52247778353`, including Python syntax/unit tests, Home Assistant hassfest, and HACS validation. Live HA dashboard validation remains outstanding.

- Unavailable-investigation control trace: the persistent-group selector validates its option against the current diagnostic groups; the start button delegates to a coordinator method that rechecks the group, saves under the state lock, and refreshes. Manual text input accepts one entity only when its current state is `unavailable`, and the coordinator rechecks that state at action time. The manual service separately supports multiple entity IDs. Status choices are validated, persisted to the availability store, and recorded as history events; `waiting` schedules a reminder, while `resolved`/`expected` remain user tracking decisions. No runtime defect was confirmed in this path. Corrected `docs/DASHBOARD.md` because its four displayed control names did not match the actual entity definitions. Live HA validation and dedicated manual-input/button persistence-failure coverage remain open.


## Focused repair-prompt lifecycle audit — 2026-12-28
- Static trace covered prompt selection against the latest in-memory report context, focused-context construction, path sanitization, pending-marker creation, Markdown write, Store persistence, marker finalization, cancellation cleanup, startup reconciliation, retained-history references, and report-directory path verification.
- No confirmed functional or path-containment defect found in the inspected implementation. Transaction sequence: prompt file and `.pending` marker are written first; the investigation record is then saved to the coordinator Store; only after durable metadata save is the marker removed. On startup, pending files absent from durable history are removed; referenced files are preserved and their stale markers cleared. A cancelled background write is awaited and its artifacts removed.
- The verifier resolves the stored path and rejects any path whose resolved parent is not the configured report directory before checking regular-file status, UTF-8 readability, and non-empty content.
- Existing focused tests cover prompt scoping, stale plan rejection, readable options, minimal history metadata, generation counts, status validation, 50-record bounds, malformed stored shapes, and stale dashboard selections.
- Remaining test-coverage gap: add focused transaction tests for Store-save failure followed by startup reconciliation, prompt-write failure after marker creation, commit-marker cleanup failure, and preservation of prior prompt files during repeated generation/retention. These are unverified failure branches, not confirmed defects. No live HA runtime validation was performed.

- Follow-up regression coverage added in `tests/test_report_transactions.py` on commit `1885804a26b29cbe64f3443649b5ff26ec613812`: Store-save failure leaves a pending prompt that startup reconciliation removes; a prompt write failure leaves a recoverable marker and no published file; commit-marker cleanup failure leaves the committed prompt intact and startup reconciliation clears the stale marker. These tests are pending exact-head CI; no runtime implementation change was needed. Repeated-generation retention preservation already had direct regression coverage.


## Follow-up audit — 2026-12-28
- PR #24 remains open, unmerged, and mergeable. At the start of this follow-up, branch head was `09a85cca8640f159d5f6633ca8728cc6f64b5328`. Exact-head push run `52317972893` passed all jobs. Exact-head pull_request run `52317977291` passed Python syntax/unit tests and Home Assistant hassfest but failed HACS validation.
- The HACS job reports only `Validation hacsjson failed`. The branch, main, and PR merge commit all contain identical `hacs.json` bytes (blob SHA `fa5835234d9154acdd8e5e7c9bad0e2773b508f6`); the HACS action image digest matches the previous successful PR run `52317610720`. That previous merge-context run passed HACS validation. No cause has been established; do not modify the manifest or disable validation based on this evidence alone. Re-run/diagnose the PR-context failure before treating PR #24 CI as green.
- Continued manual unavailable-investigation audit confirms the current-state check at text entry and a second check at coordinator action time, with persistence under the state lock and a history event after explicit action. No runtime defect has been confirmed. No live HA validation was performed.


## Manual unavailable-investigation boundary tests — 2026-12-28
- Added `tests/test_manual_unavailable_controls.py` in commit `03f58b64cbc9880d7199455a291fe3b54088b91c`, then corrected its test harness in `9245be85e1a0fda9cf6ab40a10cdd4c36b4ba40d`.
- Coverage exercises the actual text entity and button callbacks with lightweight Home Assistant stubs, and compiles the two production coordinator async methods from their AST nodes to test their actual validation/persistence order without importing the full HA runtime.
- Cases cover rejecting non-unavailable text selection, the entity becoming available between text entry and button press, Store-save failure leaving in-memory records/events and selected investigation unchanged with no listener refresh, and successful durable record/event publication.
- These tests have not yet been executed by CI at this head; treat them as added coverage, not passing tests. The AST-based coordinator harness is intentionally isolated from full HA integration behavior and does not replace live HA validation.
- PR #24 exact-head runs on prior head `f57b86686b057503c67047d564b70879bbf0eec1` passed push `52318551497` and pull_request `52318557424`, including HACS. The earlier HACS-only failure on `09a85cca8640f159d5f6633ca8728cc6f64b5328` did not reproduce on the newer head; root cause remains unknown.


## Manual unavailable-control test harness corrections — 2026-12-28
- The first CI attempt for `tests/test_manual_unavailable_controls.py` failed during fixture setup because the lightweight Home Assistant stub omitted `homeassistant.helpers.entity_registry`; added that stub in commit `00e92c0796e5026e90a4c1a457d31439a2badd3f`.
- The next run reached the tests and reported 3 assertion failures (301 passed): the text entity correctly calls `async_update_listeners` when selection changes, so expected listener counts were corrected to distinguish the text selection notification from the later committed action in commit `2249a7d238c141d79ef0143b25ad78d1f6480219`.
- The latest exact-head push run `52319297677` and pull_request run `52319307206` are in progress/queued at the time of this status update. Do not mark the new tests passing until both exact-head runs complete successfully.


## Exact-head reconciliation — 2026-12-28
- Rechecked integration handbook PR #24 at head `6159719255cfaa6d30585763ece41eae3b3f3d54`: push run `52320112425` and pull_request run `52320125980` both completed successfully. PR remains open, unmerged, and ready.
- Rechecked card handbook PR #23 at head `991ab942f6089f399f9e4d74d9dcfd2344470add`: push run `52321853656` and pull_request run `52321867315` both completed successfully. PR remains open, unmerged, and ready. This supersedes older PR #23 head/run snapshots above.
- Card History PR #22 remains open/unmerged at `2b9b11f285006f1f5ba3a5aa3ad12c8f1e0b6590`; its exact-head push/pull_request runs `52243548129` / `52243557420` passed. Phone interaction remains untested.
- Re-inspected the integration sensor/select/text/button platform definitions against `docs/DASHBOARD.md`. Current friendly names and unique IDs support the current source-derived entities, but Home Assistant may preserve older entity-registry IDs; therefore legacy-prefixed dashboard examples and the default History entity must remain pending live registry confirmation. No entity rename or speculative dashboard ID edit was made.
- This note is documentation-only. Its commit changes the PR #24 head and requires fresh exact-head push and pull_request CI before PR #24 can be considered validation-complete again.


## Validation result for the latest handbook reconciliation — 2026-12-28
- Integration PR #24 reconciliation head `ecf846da61988f8a9eee49f343afe58c27d8a907`: push run `52322522547` and pull_request run `52322532005` both completed successfully. HACS validation, Python syntax/unit tests, and Home Assistant validation passed.
- Card PR #23 reconciliation head `d33daa4d0e00cb2d1e36095fb578b8cee1bb6bf9`: push run `52322530755` and pull_request run `52322540208` both completed successfully. JavaScript validation, Node tests, HACS metadata JSON, and HACS plugin validation passed.
- Both PRs remain open, unmerged, not draft, and mergeable. These are documentation-only commits; no Home Assistant runtime or user data was changed.


## Entity inventory and dashboard reference audit — 2026-12-28
- Recounted the live source definitions on the PR #24 branch: 50 explicit fixed sensor definitions plus 10 generated repair-plan page sensor definitions = 60 fixed sensor entities; 11 selects, 4 text entities, and 4 buttons. This agrees with the handbook inventory and the prior 59-supporting-sensor count when the primary Health Overview sensor is excluded.
- Compared native dashboard entity references with current friendly-name-derived candidate IDs. The dashboard contains both current-name references and historical `home_assistant_health_manager_`-prefixed references. Those legacy IDs were not changed: Home Assistant entity-registry IDs can persist across upgrades, so the user's live registry is required to decide whether each is valid.
- Confirmed a known, separately tracked Health Overview detail reference: source on PR #24 still contains `sensor.report_verification`; PR #26 changes it to the user-confirmed `sensor.diagnostic_report_verification` and adds a regression assertion. Preserve the merge dependency #26 before #24.
- No new entity-count discrepancy or additional confirmed dashboard entity-ID defect was established in this source/documentation audit. Live registry verification remains an acceptance gate.
- This audit note is documentation-only. It creates a new PR #24 head and therefore requires fresh exact-head push and pull_request CI.


## Issue #7 phone-dashboard acceptance audit — 2026-12-28
- Reviewed the current report verifier, coordinator refresh path, dedicated verification sensor, Recorder overflow fallback, and tests against open issue #7.
- Core implementation is present: the ZIP is checked for existence, regular-file status, archive integrity, required members, and expected JSON schema; statuses distinguish verified, missing, invalid_path, unreadable, corrupt, and incomplete. The sensor exposes path, byte size, UTC modification time, member checks, and error details. Overflow fallback only claims preservation when the report verification status is verified.
- Existing tests cover complete report, missing file/path, outside-directory path rejection, incomplete archive, invalid JSON, corrupt ZIP, directory path, permission error, and verified/unverified Recorder overflow behavior.
- Found a phone-usability/documentation gap: the native dashboard did not explicitly display or explain the dedicated Diagnostic Report Verification sensor. Updated `docs/DASHBOARD.md` to add a mobile-friendly Markdown status card with path, size, modified time, verification error, verified/missing members, and a clear warning unless the report is verified, exists, and is readable. The confirmed entity ID is `sensor.diagnostic_report_verification`.
- This is a documentation/UI example improvement only; no runtime code or issue state changed. Issue #7 remains open until live HA OS acceptance is verified. The later exact-head validation checkpoint below records successful CI for the current handbook head.


## Exact-head CI and PR reconciliation — 2026-12-28 (latest check)

Live PR metadata and exact-head workflow lookup were rechecked. All four PRs remain open and unmerged; no merge or release approval was given.

- Integration PR #24, branch `docs/project-handbook`, head `d4a840d6ce97be36fd502566d8e757a8933a1005`: push run `52323541821` and pull_request run `52323549938` both completed successfully. PR is ready (not draft), mergeable.
- Integration PR #26, branch `fix/report-verification-detail-entity-id`, head `fcc762136c9dc6d04ffb716b354c0793bea0f561`: push run `52233441492` and pull_request run `52233455493` both passed. PR remains draft, open, and mergeable. Keep its sequencing dependency ahead of #24; this does not authorize merging.
- Card PR #22, branch `fix/expand-availability-history-events`, head `2b9b11f285006f1f5ba3a5aa3ad12c8f1e0b6590`: push run `52243548129` and pull_request run `52243557420` both passed. PR remains open, ready, and mergeable. Live phone interaction remains untested.
- Card PR #23, branch `docs/project-handbook-links`, live PR head `14f644132e37e41213efcebdbee406ac4570a2cd`: push run `52322778107` and pull_request run `52322791558` both passed. PR remains open, ready, and mergeable. This live PR metadata supersedes older head references in this status file and stale head/run descriptions in the PR body; recheck before merge.

The exact-head PR #24 workflows include the current handbook/test/dashboard documentation changes. Passing CI is not live Home Assistant validation and does not satisfy the outstanding HA OS/mobile acceptance gates. Preferred merge sequence remains #26 → #24 → #22 → #23, with separate explicit approval required for every merge and a separate approval for any release.


## Exact-head continuation validation — 2026-12-28 (latest)
- User reconfirmed in the live HA entity registry that the report-verification entity ID is exactly `sensor.diagnostic_report_verification`. This closes only that entity's registry check; the remaining legacy-prefixed dashboard IDs and the History sensor ID remain separate checks.
- Integration PR #24 current head `77f1692e9d98be5b04ea4e9dfedc618e5bc56eea`: push run `52325256658` and pull_request run `52325262726` both completed successfully. Each workflow passed Python syntax/unit tests, Home Assistant hassfest, and HACS validation. All six jobs were inspected and passed.
- Card PR #22 remains at `2b9b11f285006f1f5ba3a5aa3ad12c8f1e0b6590`; push `52243548129` and pull_request `52243557420` passed.
- Card PR #23 remains at `14f644132e37e41213efcebdbee406ac4570a2cd`; push `52322778107` and pull_request `52322791558` passed. Its PR body contains stale historical validation references and should be reconciled before merge.
- Integration PR #26 remains at `fcc762136c9dc6d04ffb716b354c0793bea0f561`; push `52233441492` and pull_request `52233455493` passed. It remains draft and is the source correction dependency ahead of PR #24.
- All PRs remain open and unmerged. Passing CI does not complete live HA OS/mobile acceptance. Issue #7 remains open.


## Live entity-registry confirmations and exact-head CI — 2026-12-28 continuation
- The user confirmed in the live Home Assistant entity registry that **Unavailable Entity History Events** is exactly `sensor.unavailable_entity_history_events`. This matches the companion card README/configuration default; no override or rename is required for this entity. This closes only the registry-ID check, not live History loading, pagination, expansion, or redraw behavior.
- The user previously confirmed **Diagnostic Report Verification** as exactly `sensor.diagnostic_report_verification`. This closes only that entity's registry-ID check; report-card state rendering and other legacy-prefixed IDs remain separate checks.
- Integration PR #24 is open, not draft, mergeable, and unmerged. Branch `docs/project-handbook`; exact head `eca4bb742b4858fd7761b9f454290ecc23c33a18`.
- Exact-head push workflow run `52325582594` passed: Python syntax/unit tests, Home Assistant hassfest, and HACS validation (all three jobs successful).
- Exact-head pull_request workflow run `52325593528` passed: HACS validation, Python syntax/unit tests, and Home Assistant hassfest (all three jobs successful). This supersedes earlier pending/queued notes for this head.
- Card PR #22 remains open, not draft, mergeable, unmerged at `2b9b11f285006f1f5ba3a5aa3ad12c8f1e0b6590`; historical exact-head push/pull_request runs `52243548129` and `52243557420` passed. Live History tap-to-expand remains untested.
- Card PR #23 remains open, not draft, mergeable, unmerged at `14f644132e37e41213efcebdbee406ac4570a2cd`. Its PR body contains an obsolete follow-up head reference (`e7cc4dbc808cdf6fc65f9519d2c90e09d97c55a5)); use live PR metadata as the source of truth and reconcile the description before any merge.
- Integration PR #26 remains open, draft, mergeable, unmerged at `fcc762136c9dc6d04ffb716b354c0793bea0f561`; previous exact-head CI passed. No merge or release authorization has been given.
- The card README's published beta.27 defaults confirm the two entity IDs above. The current dashboard examples still contain other legacy-prefixed IDs; the user has not yet verified those IDs in the live registry. Do not rename or alter the examples based on assumptions.


## Selected Investigation entity-registry confirmation — 2026-12-28
- The user confirmed the live Home Assistant entity ID for **Selected Investigation** is `sensor.selected_investigation`.
- The PR #24 branch source defines the sensor with unique ID `selected_investigation` and friendly name **Selected Investigation**, confirming this is the intended entity. It is distinct from **Selected Unavailable Investigation**.
- Updated `docs/DASHBOARD.md` to use `sensor.selected_investigation` in the Current diagnostics entity list and all Selected Investigation detail-card template references. No Home Assistant entity rename or runtime configuration change was made.
- Other legacy-prefixed dashboard entity IDs remain separate live registry checks; this confirmation closes only the Selected Investigation reference.
- PR #24 head `aa5c95f3d4941112ac94545406d2bf5030612d74` passed exact-head push run `52326190304` and pull_request run `52326197874`. All six jobs passed: Python syntax/unit tests, HACS validation, and Home Assistant hassfest on both events. The new documentation commit requires fresh exact-head CI.


## Focused repair prompt selector entity confirmation — 2026-12-28
- The user found the live entity ID `select.generate_focused_repair_prompt` in Home Assistant. This matches the integration's **Generate Focused Repair Prompt** selector; its source unique ID is entry-scoped with suffix `_focused_repair_prompt`.
- Updated `docs/DASHBOARD.md` to use the exact live entity ID in the Current diagnostics entity list. This selector is an explicit user-triggered local Markdown prompt action; it does not perform repairs or change HA configuration.
- The similarly named legacy-prefixed selector reference is no longer used in the dashboard example. Other legacy-prefixed dashboard IDs remain unverified and must be checked individually.


## Investigation selector entity-registry confirmation — 2026-12-28
- The user confirmed the live Home Assistant entity ID for **Investigation to Update** is `select.investigation_to_update`.
- Updated the dashboard example to use the exact registry-confirmed ID instead of the legacy-prefixed `select.home_assistant_health_manager_investigation_to_update` example. This closes only this selector's entity-ID check; other legacy-prefixed controls remain unverified.
- No Home Assistant entity rename, configuration change, or runtime behavior change was made.
- PR #24 head `7f794e5505e74c0ea117e7736400dda48f853134` passed exact-head push run `52327469589` and pull_request run `52327479212`; the dashboard correction and status/checklist update now require fresh exact-head CI.


## Investigation Status selector entity-registry confirmation — 2026-12-28
- The user confirmed the live Home Assistant entity ID for **Investigation Status** is `select.investigation_status`.
- Updated `docs/DASHBOARD.md` to use the exact registry-confirmed ID instead of the legacy-prefixed example. This closes only this selector's entity-ID check; remaining legacy-prefixed controls still require individual verification.
- No Home Assistant entity rename, configuration change, or runtime behavior change was made.
- Before this documentation correction, PR #24 head `464cb6ae270b1df42f7f04650d42d570f26d9d97` passed exact-head push run `52327755961` and pull_request run `52327763706`; the dashboard/status/checklist updates below require fresh exact-head CI.


## Unknown Entity to Classify selector entity-registry confirmation — 2026-12-28
- The user confirmed the live Home Assistant entity ID for **Unknown Entity to Classify** is `select.unknown_entity_to_classify`.
- Updated `docs/DASHBOARD.md` to use this exact registry-confirmed ID instead of the legacy-prefixed `select.home_assistant_health_manager_unknown_entity_to_classify` example. This closes only this selector's entity-ID check; other legacy-prefixed controls remain unverified.
- No Home Assistant entity rename, configuration change, or runtime behavior change was made.
- Exact-head push and pull_request CI must be checked after this dashboard/status/checklist documentation update.


## Entity classification review selector entity-registry confirmation — 2026-12-28
- The user confirmed the live Home Assistant entity ID for **Entity classification to review** is `select.entity_classification_to_review`.
- Updated `docs/DASHBOARD.md` to use this exact registry-confirmed ID instead of the legacy-prefixed `select.home_assistant_health_manager_entity_classification_to_review` example. This closes only this selector's entity-ID check; other legacy-prefixed controls remain unverified.
- No Home Assistant entity rename, configuration change, or runtime behavior change was made.
- Exact-head push and pull_request CI must be checked after this dashboard/status/checklist documentation update.


## Confirm classification review control entity-registry confirmation — 2026-12-28
- The user confirmed the live Home Assistant entity ID for **Confirm selected classification review** is `select.confirm_entity_classification_review`.
- Updated `docs/DASHBOARD.md` to use this exact registry-confirmed ID instead of the legacy-prefixed example. This closes only this control's entity-ID check; other legacy-prefixed controls remain unverified.
- No Home Assistant entity rename, configuration change, or runtime behavior change was made.
- Exact-head push and pull_request CI must be checked after this dashboard/status/checklist documentation update.


## Classification value selector entity-registry confirmation — 2026-12-28
- The user confirmed the live Home Assistant entity ID for **Classification value to apply** is `select.entity_classification_value`.
- Updated `docs/DASHBOARD.md` to use this exact registry-confirmed ID instead of the legacy-prefixed example. This closes only this selector's entity-ID check; other legacy-prefixed controls remain unverified.
- No Home Assistant entity rename, configuration change, or runtime behavior change was made.
- Exact-head push and pull_request CI must be checked after this dashboard/status/checklist documentation update.


## Entity IDs to Classify text entity-registry confirmation — 2026-12-28
- The user confirmed the live Home Assistant entity ID for **Entity IDs to Classify** (comma-separated text field) is `text.entity_id_to_classify`.
- Updated `docs/DASHBOARD.md` to use this exact registry-confirmed ID instead of `text.home_assistant_health_manager_entity_classification_target`. This closes only this text field's entity-ID check; remaining legacy-prefixed dashboard IDs still require individual confirmation.
- No Home Assistant entity rename, configuration change, or runtime behavior change was made.
- Exact-head push and pull_request CI must be checked after this dashboard/status/checklist documentation update.


## Entity Classification Reason text entity-registry confirmation — 2026-12-28
- The user confirmed the live Home Assistant entity ID for **Entity Classification Reason** is `text.entity_classification_reason`.
- Updated `docs/DASHBOARD.md` to use this exact registry-confirmed ID instead of `text.home_assistant_health_manager_entity_classification_reason`. This closes only this text field's entity-ID check; remaining legacy-prefixed dashboard IDs still require individual confirmation.
- No Home Assistant entity rename, configuration change, or runtime behavior change was made.
- Exact-head push and pull_request CI must be checked after this dashboard/status/checklist documentation update.


## Live entity-registry confirmation — 2026-12-28
- User confirmed **Apply Entity Classification** is `button.apply_entity_classification` in the live Home Assistant entity registry.
- Updated the dashboard example to use this confirmed ID instead of the legacy-prefixed reference. This confirms the entity ID only; live classification action behavior remains a separate validation gate.


## Live entity-registry confirmation — 2026-12-28
- User confirmed **Remove Entity Classification** is `button.remove_entity_classification` in the live Home Assistant entity registry.
- Updated the dashboard example to use this confirmed ID instead of the legacy-prefixed reference. This confirms the entity ID only; live classification-removal behavior remains a separate validation gate.


## Exact-head CI confirmation — 2026-12-28
- Integration PR #24 head `ed74930e4c59bcea277a6d9629909c0b38afa95e` passed push workflow run `52330634991` and pull_request workflow run `52330637990`.
- All six jobs passed across the two runs: Python syntax/unit tests, Home Assistant hassfest, and HACS validation.
- This validates that exact head only. Subsequent documentation commits require their own exact-head CI checks.


## Live entity-registry confirmations — 2026-12-28
- User confirmed the exact Home Assistant entity ID for Classification Review Interval: `select.classification_review_interval`. The dashboard example now uses this confirmed ID; the prior legacy-prefixed reference was replaced.
- User confirmed the exact Home Assistant entity ID for Repair Investigations: `sensor.repair_investigations`. The dashboard history template now reads this confirmed entity; the prior legacy-prefixed reference was replaced.
- These confirmations close the two corresponding entity-registry ID checks only. They do not establish live dashboard rendering, attribute availability, or workflow behavior; those remain separate validation gates.


## Exact-head CI validation — 2026-12-28
- The dashboard entity-ID corrections and registry-confirmation documentation passed both exact-head GitHub Actions workflows on `7babdc4c2035f8e6d571117996cf953c657ab5a0`.
- Push run `52331197031`: all three jobs passed — Python syntax and unit tests, Home Assistant hassfest validation, and HACS validation. All steps completed successfully.
- Pull-request run `52331200579`: all three jobs passed — Python syntax and unit tests, Home Assistant hassfest validation, and HACS validation. All steps completed successfully.
- This validates repository syntax/tests and static integration/HACS checks at this exact commit. It does not validate live Home Assistant dashboard rendering, runtime attributes, or user workflows.


## Dashboard live-validation contract review — 2026-12-28
- Source review confirms `sensor.repair_investigations` reports the investigation count as its state and exposes `investigations`, `status_counts`, and `retained_limit` attributes; the retained limit is 50. The dashboard history template reads the `investigations` attribute, matching the source contract.
- Source review confirms `select.classification_review_interval` offers `manual`, `30`, `60`, and `90`, with the saved review interval defaulting to `90` when no value is stored. The dashboard presents this selector as the cadence control.
- These are source-derived expectations, not live-state observations. Phone-based validation of the sensor's actual attributes and the selector's displayed options/current value remains open.


## Live dashboard contract confirmation — 2026-12-28
- User inspected `sensor.repair_investigations` in live Home Assistant Developer Tools → States. The `investigations`, `status_counts`, and `retained_limit` attributes are present; two records are exposed, counts show one `in_progress` and one `prompt_generated`, and `retained_limit` is 50. Both displayed prompt-verification records report `verified`, `exists: true`, and `readable: true`.
- User inspected `select.classification_review_interval` in live Home Assistant. Current state is `90`; options are `manual`, `30`, `60`, and `90`. This matches the source contract and expected default value; the live state does not establish whether 90 was explicitly selected or supplied as the default.
- These checks confirm live entity attributes/options and values. They do not yet prove the Lovelace dashboard renders correctly or that classification review actions behave correctly.
- PR #24 remains open and unmerged at head `7b3bc347d37efe69ed787351a54711f53a3362ea`. Exact-head push run `52331491861` and pull_request run `52331494668` both completed successfully; all six jobs and their steps passed (Python syntax/unit tests, Home Assistant hassfest, and HACS validation).


## Repair History release and live validation — 2026-12-28
- Card PR #24 added the dedicated Repair History tab, reading the live `sensor.repair_investigations` entity by default. It displays focused repair investigation records separately from the availability-event History view.
- Card PR #24 merged as `1ffb3c03597022bcc3b67be4b64804d665d3f373`. The approved card release `v0.1.0-beta.28` was published at https://github.com/kraroed/lovelace-home-assistant-health-manager-card/releases/tag/v0.1.0-beta.28.
- Exact release-commit validation run `52338073808` passed (JavaScript syntax, card Node tests, HACS metadata, and HACS plugin validation).
- User confirmed the installed card version is `0.1.0-beta.28`, the Repair History tab is present, both live records are visible (`integration_idaho_falls_snow` and `integration_home_assistant_health_manager`), and their displayed statuses are correct (`prompt_generated` and `in_progress`). This is targeted live dashboard validation for Repair History; it does not validate all error/empty states or the separate expandable availability History behavior.
- The integration sensor's live attributes had separately been confirmed: two records, status counts one `prompt_generated` and one `in_progress`, both prompt files verified/existing/readable, and retention limit 50.


## Documentation-branch exact-head CI and synchronization — 2026-12-28
- Updated handbook branch `docs/project-handbook` head: `96ed6af627c93278bd43c4303577de2fe759e41c`.
- Exact-head push workflow run `52346121088` completed successfully. All three jobs passed: Python syntax/unit tests, Home Assistant hassfest, and HACS validation. No new pull_request-event run was returned for this exact head; the earlier PR-event pass applies to its earlier commit only.
- Live GitHub reports integration PR #24 open and not draft. Compared with current `main` at `c4fd6b441e313e03c36b9519fb0952804c61ef52`, the branch is one commit behind and diverged; PR metadata reports `mergeable_state: dirty`. Reconcile the merged PR #30 dashboard documentation change with this branch and recheck mergeability before any merge request. Do not merge without explicit approval.


## PR #30 dashboard-documentation reconciliation — 2026-12-28
- The PR #24 handbook branch previously still contained the obsolete standalone Markdown card for focused repair history, even though integration PR #30 had removed that example from `main` and directed users to the custom card's Repair History view.
- Removed that standalone Markdown card from `docs/DASHBOARD.md` on the handbook branch at commit `466585bfb42d6594e95c784ac2ac615df966a067`. The dashboard guide now explicitly states that focused repair-prompt investigations are displayed in the custom card's Repair History view and no separate Markdown card is required.
- This preserves the user's explicit dashboard preference and reconciles the substantive PR #30 change. Recheck PR #24 mergeability and exact-head CI after this correction; do not merge without explicit approval.


## Latest cross-repository reconciliation — 2026-12-28

### Card Repair History live validation
- User confirmed installed card version `0.1.0-beta.28`, the Repair History tab is present, both current records are visible, and their statuses are correct: `integration_idaho_falls_snow` (`prompt_generated`) and `integration_home_assistant_health_manager` (`in_progress`). This confirms the populated Repair History view in the live dashboard; it does not validate every empty/error state or the separate availability History interaction.

### Card availability History PR #22
- Branch: `fix/expand-availability-history-events`.
- Latest head: `d26186bdc8d0632365726abb54bb9aeac489c1d2`.
- The branch now includes the beta.28 Repair History implementation, default sensor configuration, seven-view test, beta.28 version label, and HACS `render_readme: true` metadata, alongside expandable availability History, event explanations, malformed-record handling, stable expansion restoration, and empty/paginated-source fallback tests.
- Exact-head push workflow run `52348537801` is queued/in progress; do not record it as passed until all steps complete. Previous head `9d79abe4589e8678960e229d913b052973a481b9` passed run `52347670855` with 63 Node tests, but a later run `52348326108` failed only HACS plugin validation because the branch manifest lacked `render_readme: true`. The manifest was corrected on the latest head.
- PR #22 remains open and unmerged. GitHub currently reports `mergeable: false`; compare with card `main` shows one commit behind and diverged. No current pull_request-event workflow run was returned. Resolve base-branch divergence and obtain current CI before considering merge.
- The user's beta.28 live validation applies only to Repair History. Expandable availability History remains untested in a released build and requires a separate explicit release approval and phone test.

### Card documentation PR #23
- Branch `docs/project-handbook-links`, latest head `eb9532f213247e3048fc5db4bc451ee5ef729456`.
- Exact-head push workflow run `52348158812` passed JavaScript syntax, all 31 Node tests, HACS metadata JSON, and HACS plugin validation. No pull_request-event run was returned for this head.
- PR #23 remains open and unmerged; GitHub reports `mergeable: false`, and the branch is one commit behind/diverged from card `main`.
- README describes beta.28 as the current published release and keeps PR #22's expandable History changes clearly marked as pending until released.

### Integration PR dependencies and merge progress
- Integration PR #26 was approved for merge by the user, moved from draft to ready, and squash-merged on 2026-12-28. Merge commit: `a040587caa925b1fbbca39e2d319ddadc040d239`. Exact-head push run `52233441492` and pull_request run `52233455493` passed before merge. It corrects the Health Overview detail entity ID to the user-confirmed `sensor.diagnostic_report_verification`.
- Integration handbook PR #24 is the next dependency. Its head before this status correction was `73f810ffdbc069327b9d04ff7f2a8967bdda0d84`; exact-head push run `52348676778` and pull_request run `52348680528` passed. After PR #26 merged, a fresh metadata read confirmed PR #24 is mergeable. This status update changes the PR head, so new exact-head CI is required before merge.
- Integration PRs #25, #27, #28, and #29 remain open/draft; recheck their live heads and CI before any merge.
- Preferred remaining dependency order is integration PR #24, card PR #22, then card PR #23. Card PRs #22 and #23 are currently not mergeable and must be reconciled first. No release or Home Assistant runtime/configuration change was made.


## Merge execution update — 2026-12-28
- User instructed: “Continue to merge,” authorizing continuation of the previously documented dependency sequence.
- Integration PR #26 was successfully squash-merged after both exact-head workflows passed. Merge commit: `a040587caa925b1fbbca39e2d319ddadc040d239`.
- PR #24 metadata was re-read after the merge and returned `mergeable: true`. Its documentation branch was then updated to record PR #26's completed merge and current card PR states. The new PR #24 head requires fresh push and pull_request CI before merge.
- Card PR #22 remains open at `d26186bdc8d0632365726abb54bb9aeac489c1d2`, push run `52348537801` passed, but GitHub reports `mergeable: false` and no current pull_request-event run was returned.
- Card PR #23 remains open at `efaee9e4dcf218a54db06061944e1de89a148014`, push run `52348742552` passed, but GitHub reports `mergeable: false` and no current pull_request-event run was returned.


## Final approved merge sequence — 2026-12-28

The user instructed “Continue to merge,” authorizing the previously documented dependency sequence. All four existing PRs are now merged; this section supersedes earlier status snapshots in this file that describe these PRs as open.

### Integration repository
- PR #26, Health Overview report-verification detail entity ID correction, squash-merged as `a040587caa925b1fbbca39e2d319ddadc040d239`. Exact-head push run `52233441492` and pull_request run `52233455493` passed before merge.
- PR #24, project handbook and continuation workflow, final head `d32e360c880dd739d372601f9a831449c2ce0d25`, squash-merged as `46f1fcf2427a5dc02da8b654141938a666739a53`. Exact-head push run `52350148581` and pull_request run `52350152237` both passed Python syntax/unit tests, Home Assistant hassfest, and HACS validation.
- Integration main HEAD after these merges: `46f1fcf2427a5dc02da8b654141938a666739a53`. Post-merge push run `52350337734` completed successfully.

### Card repository
- PR #22, expandable availability History, synchronized feature head `ab6dd9a6927a4cb3538df8a834c0a717dfdd183e`, squash-merged as `0a9a847091f8f166c8a56471170050f07474c2cd`. Exact-head push run `52350418693` and pull_request run `52350428805` both passed JavaScript syntax, all 63 Node tests, HACS metadata JSON, and HACS plugin validation.
- PR #23, card project documentation, synchronized documentation head `0f403cb37b837a2cf6090a39c000d5f373b55ab2`, squash-merged as `2c6a7b38a1a44879ef5179e57b6ad4b4b84fd252`. Exact-head push run `52350748579` and pull_request run `52350756933` both passed JavaScript syntax, all 31 Node tests, HACS metadata JSON, and HACS plugin validation.
- Card main HEAD after these merges: `2c6a7b38a1a44879ef5179e57b6ad4b4b84fd252`. Post-merge push run `52350936105` completed all eight validation steps successfully; final workflow cleanup was still in progress at the last poll.

### Release and live-validation boundary
- The published card release remains `v0.1.0-beta.28`; no new release was published during this merge sequence.
- User-confirmed live behavior on beta.28: Repair History tab present, both current records visible, statuses correct.
- Expandable availability History is now in card main but is not included in the published beta.28 release. It still requires separate release approval and live phone validation after installation.
- No Home Assistant configuration/runtime change was made. Do not infer live behavior from CI.


## Final live merge-state reconciliation — 2026-12-28

This snapshot supersedes earlier PR-state entries in the document. The user authorized continuation of the documented merge sequence. The following additional merges were observed in live GitHub state during this reconciliation:

- Integration PR #28 merged as `2da4fad88214ef27cba3ded306dd369c5becd494` from head `41f8ad1464d012646a72a32bbce63cdd1bf808f0`; exact-head push `52245070267` and pull_request `52245073049` passed.
- Integration PR #29 merged as `38c0942622ae128373990135f94480b385c48858` from head `900366e71bced9ec56aef8789bea2e242e0718ad`.
- Integration status PR #31 merged as `06d8948bc408be96e42697aaf88c76e726404513` from head `51cbb938e6a154928fabe051febfe47e578fad57`; its exact-head push `52351130140` and pull_request `52351163187` passed.
- Integration main is now `38c0942622ae128373990135f94480b385c48858`; post-merge push run `52351740915` passed.
- PR #28's first post-merge push run `52351484943` reported a HACS-only generic invalid-`hacs.json` failure despite Python tests and hassfest passing. A later main push run after PR #29, `52351740915`, passed. Treat the earlier HACS failure as non-reproducing/transient; no manifest change or validation bypass was made.
- Integration PR #25 (release-tag/manifest version guard) and PR #27 (bulk-classification service description) have since merged; the later merge record below supersedes the earlier draft-state note.

Card repository final state:
- Card PR #22 merged as `0a9a847091f8f166c8a56471170050f07474c2cd` from synchronized head `ab6dd9a6927a4cb3538df8a834c0a717dfdd183e`; exact-head push `52350418693` and pull_request `52350428805` passed.
- Card PR #23 merged as `2c6a7b38a1a44879ef5179e57b6ad4b4b84fd252` from synchronized head `0f403cb37b837a2cf6090a39c000d5f373b55ab2`; exact-head push `52350748579` and pull_request `52350756933` passed.
- Card status PR #25 merged as `ff0984bb35f2ad2d7889f87cf55c318956f24d21` from head `bd6336ee7ed2c0c70ef99ab05c123de9a509c0df`; exact-head push `52351137458` passed and pull_request run `52351169873` passed after one HACS-only retry. The first PR-context HACS attempt failed with a generic invalid-`hacs.json` message; the rerun passed without any manifest change.
- Card main post-merge push run `52351582711` passed.

Release and runtime boundaries:
- Published card release remains `v0.1.0-beta.28`. No new card or integration release was published in this work.
- User live-confirmed beta.28 Repair History: tab present, both current records visible, statuses correct.
- Expandable availability History is merged into card main but is not in the published beta.28 release. A separately approved release and live phone test are still required.
- No Home Assistant configuration or runtime changes were made.


## Final merge reconciliation after continued approval — 2026-12-28

The user continued to authorize merging the remaining open PRs. All previously open PRs in both repositories are now merged; live GitHub reports no open PRs.

### Integration merges after PR #31
- PR #28 — availability history event-list/storage limits — merge `2da4fad88214ef27cba3ded306dd369c5becd494`; exact-head push `52245070267` and pull_request `52245073049` passed.
- PR #29 — single-entity classification updates while preserving create-only bulk behavior — merge `38c0942622ae128373990135f94480b385c48858`; synchronized head `900366e71bced9ec56aef8789bea2e242e0718ad`; exact-head push `52351534378` and pull_request `52351543083` passed.
- PR #27 — bulk-classification service description — merge `3697c2912bae631719c0fa7be87b3f6caef2bb9f`; synchronized head `bac9c7d83e7f2fa36a692342446c2845dfe3e817`; exact-head push `52351777667` and pull_request `52351785417` passed.
- PR #25 — release-tag/manifest version guard — merge `393e97fabe80de80ba7c87d225ab8fcca049eb50`; synchronized head `d60eebd44602b223f5a5cb24ab02de7920ff1c24`; exact-head push `52351965479` and pull_request `52351972728` passed. The tag-only comparison job is skipped on ordinary branch and PR events by design.
- Integration main is now `b68e9e7d1040863a33ee519f45632dc639db7c7e`; post-merge push run `52352243305` passed Python syntax/unit tests, hassfest, and HACS validation.

### Card validation boundary
- Card PR #22 (expandable availability History), #23 (card documentation), and #25 (status reconciliation) are all merged. Latest card main: `c87c9cf96ed222d305b6dc0b357dc2aae5226d05`.
- Latest card post-merge push run `52352271147`: JavaScript syntax, all 63 Node tests, and HACS metadata JSON parsing passed; the HACS plugin validation action failed only its `hacsjson` check with the generic message that `hacs.json` is invalid. The manifest remains unchanged and contains `name`, `content_in_root`, `filename`, and `render_readme`; current HACS documentation lists these as supported keys. Do not remove supported metadata or bypass the validator without a reproducible diagnosis.
- This is a post-merge CI issue, not an open PR. No Home Assistant runtime/configuration changes were made.

### Release boundary
- Card release remains `v0.1.0-beta.28`; no new release was published.
- User-confirmed live beta.28 behavior remains Repair History tab present, both records visible, and statuses correct.
- Expandable availability History is merged to card main but remains unreleased; it needs separate release approval and live phone validation.

## Authoritative post-merge reconciliation — 2026-12-28

This section supersedes earlier historical snapshots in this file that list already-merged PRs as open, draft, or awaiting approval. Live GitHub was rechecked after the continued merge authorization.

### Current repositories and CI
- Integration repository: kraroed/home-assistant-health-manager; main HEAD 630fda813414bf1906730dcc25cd4689c08c7389 (PR #33 merge). Exact main push workflow run 52352724878 completed successfully: Python syntax and unit tests, Home Assistant hassfest, and HACS validation passed. The release-tag comparison was skipped on this ordinary branch push as intended.
- Card repository: kraroed/lovelace-home-assistant-health-manager-card; main HEAD c87c9cf96ed222d305b6dc0b357dc2aae5226d05 (PR #26 merge). Exact main push workflow run 52352271147 completed successfully: JavaScript syntax, all 63 Node tests, HACS metadata JSON, and HACS plugin validation passed. A prior HACS-only failure did not reproduce; no manifest changes or validator bypass were needed.
- Live GitHub reported zero open pull requests in both repositories at this reconciliation.

### Final integration merge sequence
- PR #25 release-tag/manifest version guard: merge 393e97fabe80de80ba7c87d225ab8fcca049eb50; exact-head push 52351965479 and pull_request 52351972728 passed.
- PR #27 bulk-classification service description: merge 3697c2912bae631719c0fa7be87b3f6caef2bb9f; exact-head push 52351777667 and pull_request 52351785417 passed.
- PR #28 availability-history event-list/storage limits: merge 2da4fad88214ef27cba3ded306dd369c5becd494; exact-head push 52245070267 and pull_request 52245073049 passed.
- PR #29 single-entity classification updates: merge 38c0942622ae128373990135f94480b385c48858; synchronized exact-head push 52351534378 and pull_request 52351543083 passed.
- PR #31 integration status reconciliation: merge 06d8948bc408be96e42697aaf88c76e726404513.
- PR #32 subsequent integration status reconciliation: merge b68e9e7d1040863a33ee519f45632dc639db7c7e.
- PR #33 final merge/checklist reconciliation: merge 630fda813414bf1906730dcc25cd4689c08c7389; exact-head push 52352578695 and pull_request 52352589186 passed.

### Final card merge sequence
- Card PR #22 expandable availability History: merge 0a9a847091f8f166c8a56471170050f07474c2cd; exact-head push 52350418693 and pull_request 52350428805 passed.
- Card PR #23 project documentation: merge 2c6a7b38a1a44879ef5179e57b6ad4b4b84fd252; exact-head push 52350748579 and pull_request 52350756933 passed.
- Card PR #24 Repair History: merge 1ffb3c03597022bcc3b67be4b64804d665d3f373; this feature was published as beta.28.
- Card PR #25 project status reconciliation: merge ff0984bb35f2ad2d7889f87cf55c318956f24d21.
- Card PR #26 final project-state reconciliation: merge c87c9cf96ed222d305b6dc0b357dc2aae5226d05.

### Release and live validation boundary
- Latest published integration release remains 0.1.0-beta.18; no new integration release was published. The known beta.18 manifest/tag version inconsistency remains a documented historical release issue; do not rewrite the published tag. Future tag pushes are checked against the manifest by the merged release guard.
- Latest published card release remains v0.1.0-beta.28; no new card release was published.
- User confirmed live beta.28 Repair History: installed version 0.1.0-beta.28, tab present, both current records visible, and statuses correct. This is live validation of Repair History only.
- Expandable availability History is merged into card main but is not part of beta.28. It still requires separate release approval, installation, and live phone validation of expansion, one-at-a-time behavior, event explanations, and redraw persistence.
- No Home Assistant configuration or runtime changes were made during this merge/reconciliation work.

### Next bounded work
1. Reconcile the project handbook/checklist against this final state (this documentation PR).
2. Continue the deep consistency audit against current integration/card source and tests, prioritizing data-contract, privacy-boundary, persistence, and UI fallback discrepancies.
3. Keep the expandable History release and live phone test as explicit gates; do not publish without separate approval.


## Dashboard contract regression found and corrected in review — 2026-12-28
- The current source confirms unavailable investigation groups are published by sensor.unavailable_details and integration attention-domain records by sensor.integration_details. The compact Health Overview/Health Status sensors do not own these collections.
- A review of merge history found PR #30 correctly removed the standalone Repair History Markdown panel and corrected the detail-sensor data sources. The later PR #29 integration merge reintroduced a stale docs/DASHBOARD.md snapshot while applying its classification-control documentation change, silently reverting both corrections.
- The correction is now included in the open documentation reconciliation PR #34: restore both detail-sensor paths, remove the standalone focused Repair History panel, and add regression tests. This does not change integration runtime behavior or Home Assistant configuration.



## Live entity-ID evidence boundary — 2026-12-28
- The five detail sensors sensor.unavailable_details, sensor.unknown_details, sensor.integration_details, sensor.investigation_details, and sensor.diagnostic_details were explicitly observed in the user's Home Assistant on 2026-11-24.
- select.investigation_status was explicitly observed in Developer Tools on 2026-11-19.
- sensor.repair_investigations was explicitly observed in Home Assistant on 2026-11-25 and reconfirmed with its current attributes on 2026-12-28. sensor.diagnostic_report_verification was confirmed on 2026-12-05 and reconfirmed on 2026-12-28.
- Do not promote source-derived entity IDs to live-confirmed status. The card default sensor.unavailable_entity_history_events and remaining selected-investigation/classification IDs still need exact registry confirmation. The detailed ledger is in docs/HA_OS_TEST_CHECKLIST.md.



## Newly opened post-merge follow-up PRs — 2026-12-28
- Integration PR #34 (this documentation reconciliation) is open and contains the final merge/release state, dashboard contract regression correction, regression tests, and live entity-ID evidence ledger. Its exact current head and CI must be rechecked before any merge.
- Integration PR #35: https://github.com/kraroed/home-assistant-health-manager/pull/35 upgrades actions/checkout v4→v7 and actions/setup-python v5→v7. Python 3.13 and test commands are unchanged. Exact-head push run 52354099325 and pull_request run 52354125245 both passed on head fac616b6e7df826dbed4d9f11a1fcad14bf2ac7b.
- Card PR #27 (documentation status reconciliation) has exact-head push run 52353913956 and pull_request run 52353941322 passing after one HACS-only generic manifest failure was rerun successfully. Its current branch head must be rechecked after its latest documentation note.
- Card PR #28: https://github.com/kraroed/lovelace-home-assistant-health-manager-card/pull/28 upgrades actions/checkout v4→v7 and actions/setup-node v4→v7; the card test runtime remains Node 20. Exact-head push run 52354107017 and pull_request run 52354132359 passed on head 15ef8c8d1a091abae414e9b15d9b695a9dbc1ce3.
- These four PRs were opened after the earlier merge authorization and remain unmerged. Do not infer approval to merge them from the earlier merge sequence; obtain separate explicit approval.
