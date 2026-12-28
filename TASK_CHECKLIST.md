# Project task checklist

Update this checklist as work is completed. Link the relevant PR, commit, CI run, release, or user confirmation. Do not mark a task complete based on intent alone.

## Project documentation and governance
- [x] Define shared scope and safety commitments in `PROJECT_SCOPE.md`.
- [x] Establish continuation and evidence rules in `AGENTS.md`.
- [x] Record current repositories, installed versions, known state, and active PR in `CURRENT_STATUS.md`.
- [x] Establish roadmap and development workflow.
- [x] Refresh integration README's release/status references: beta.18 is the latest published and last user-reported installed baseline; beta.15 results remain historical. Updated on the documentation branch; exact head/CI recorded in `CURRENT_STATUS.md`.
- [x] Refresh `docs/HA_OS_TEST_CHECKLIST.md`: beta.15 installation evidence is explicitly historical; beta.18 is the current reported baseline; entity inventory now distinguishes 60 fixed sensor entities (50 literal named sensors plus 10 generated repair-plan page sensors) from dynamic detail-page sensors. A fresh beta.18 live regression pass remains open.
- [x] Add a handbook index to both repository READMEs and cross-link the repositories (integration handbook PR #24; card handbook PR #23). Both remain open; recheck live exact-head CI before any merge.
- [x] Reconcile integration main CI, beta release metadata, and tag targets. Main HEAD `ed2d3f928cd795ff337ff548910085b809487631` passed main-branch push run `47755712309`; run `52230239879` was on `docs/project-handbook` at the same base commit, not on main. Beta.18 tag points to the main commit and its manifest declares beta.16. The mismatch is documented; PR #25 adds a future exact-tag/manifest guard with unit-tested comparison logic. Both CI runs passed on head `5fbed3f35984f1d9933947678376b76bdfed2bd4` (push `52236046150`, pull_request `52236053241`).

## Consistency audit follow-ups
- [x] Prepare Node 24-compatible GitHub Actions updates in focused PRs: integration PR #35 upgrades checkout v4→v7 and setup-python v5→v7; card PR #28 upgrades checkout v4→v7 and setup-node v4→v7. The card's project test runtime remains Node 20. Exact-head push and pull_request workflows passed for both PRs. [ ] Merge only after separate user approval.
- [x] Confirmed and reconfirmed the live report-verification entity ID: the user verified `sensor.diagnostic_report_verification` in Home Assistant on 2026-12-05 and again on 2026-12-28. This closes the registry check for this entity; other legacy-prefixed dashboard IDs remain separate pending checks. Integration README/checklist references are corrected on PR #24; PR #26 corrects the Health Overview detail reference and adds regression coverage (both CI runs passed on head `fcc762136c9dc6d04ffb716b354c0793bea0f561`).
- [x] Correct integration README classification control wording to `Entity IDs to Classify (comma-separated)`.
- [x] Reconcile the integration Health Overview `detail_entities` reference for report verification (PR #26; push run `52233441492` and pull_request run `52233455493` passed on head `fcc762136c9dc6d04ffb716b354c0793bea0f561`).
- [x] Preserve the explicit user-approval gate: no audit PR has been merged and no release has been published. PR #25 remains a draft workflow-only guard proposal.

## Additional consistency corrections
- [x] Update `docs/ARCHITECTURE.md` to describe the narrowly bounded update-entity attribute allowlist, registry association, and 100-entity cap.
- [x] Align the integration README privacy wording with the architecture and collector: no wholesale entity-attribute collection, but a bounded allowlist of update-entity metadata fields is read from at most 100 update entities.
- [x] Correct AI prompt privacy wording against `repair_prompt.py` and `tests/test_repair_prompt.py`: config-entry titles are excluded, while bounded update-entity titles, release summaries, and finding titles may be included after best-effort redaction. README now accurately identifies those fields and retains the manual-review warning.
- [x] Align `AGENTS.md` with the approved allowlist: prohibit raw entity-attribute values while permitting documentation of field names and bounded collection rules; clarify that Recorder database/history queries are outside the integration's collection scope.
- [x] Clarify the read-only boundary: diagnostic collection does not alter Home Assistant configuration/entities/devices, while explicit user actions may write the integration's own local reports, observation/history, classification/investigation metadata, and focused prompt files.
- [x] Apply the same precise system-boundary wording to the HA OS test checklist; avoid the ambiguous blanket claim that the integration is entirely read-only.
- [x] Remove an unrelated ArcGIS reference accidentally carried into the Home Assistant project scope.
- [x] Update integration README collection limits (100 update entities, 250 integration domains, 20 attention domains), unavailable-investigation controls/services, and Marketplace baseline.
- [x] Add a pending beta.18 regression record to the HA OS checklist; do not reuse beta.15 checkmarks as beta.18 evidence.
- [x] Remove a contradictory beta.15 checklist expectation that said the historical installation had not passed, despite the recorded user-reported install/restart and successful empty-text-helper regression check. The checklist now preserves the partial result and explicitly leaves the pre-release-toggle record and broader log review open.
- [x] Add card Marketplace installation instructions and clarify supporting entity/page data and History fallback in the card README.
- [x] Align `services.yaml` bulk-classification description with the actual multi-entity schema (PR #27 head `490ba87c42b90481ea81453a0ac2df904f05faa4`; push run `52233785696` and pull_request run `52233791252` passed; merge approval remains separate).
- [x] Extract the release tag/manifest comparison into `scripts/check_release_version.py` and add unit tests for exact match, mismatches, missing tag/version, and leading-`v` mismatch (PR #25 head `5fbed3f35984f1d9933947678376b76bdfed2bd4`; push run `52236046150` and pull_request run `52236053241` passed).
- [x] Clarify availability-history limits: the local store retains up to 1,000 events while the dedicated sensor and Health Overview expose the latest 100; PR #28 adds explicit limit metadata, preserves `retained_limit` as a backwards-compatible alias, centralizes the event-list limit used by both data paths, and tests the shared constants and event-category note. Follow-up malformed-tail fix retains the newest 1,000 valid events in append order. PR #28 head `41f8ad1464d012646a72a32bbce63cdd1bf808f0`; push run `52245070267` and pull_request run `52245073049` passed.
- [x] Recount the sensor platform from the current source: 50 literal named sensor tuples (including Health Status and Health Overview) plus 10 generated repair-plan page sensors = 60 fixed sensor entities (59 supporting sensors when Health Overview is excluded); additional paginated detail-page sensors are dynamic. The HA OS checklist now states this source-derived count.
- [x] Audit dashboard collection attribute ownership against `sensor.py`: `unavailable_investigation_groups` belongs to `sensor.unavailable_details`, and integration attention-domain records belong to `sensor.integration_details` under `integration_inventory.attention_domains`; neither collection is exposed by the compact Health Overview/Health Status summary attributes. Correct the dashboard template and document the summary/detail contract.
- [x] Check Recorder overflow behavior for those dashboard detail sensors. `recorder_safe_attributes` replaces oversized payloads with an explicit overflow marker; the dashboard now warns on overflow rather than interpreting missing collections as an empty group/attention list. Architecture docs record this consumer contract. The dashboard also warns when either detail sensor is unknown/unavailable, directing users to verify the entity registry rather than showing a false empty state.
- [ ] Verify the native dashboard sample entity IDs against the actual HA entity registry before renaming them. Current source friendly names do not derive several legacy-prefixed IDs used by `docs/DASHBOARD.md` (selected investigation, repair investigations, classification selects, classification text helpers, and classification buttons). Keep the examples unchanged until the user's live registry is checked.
- [ ] Confirm the actual entity-registry ID for `Unavailable Entity History Events` before assuming the card's default `sensor.unavailable_entity_history_events` matches this installation. If the registry uses a preserved prefixed ID, configure the card to that ID rather than renaming the entity; the Health Overview fallback remains available.
- [ ] Reconcile integration issue #7 after the next beta.18 live report-verification pass. Current main includes physical ZIP/member/schema verification, a phone-friendly verification sensor, and tests for verified, missing, invalid-path, incomplete, corrupt, invalid-JSON, directory, and permission-error cases. The issue remains open for live acceptance; do not close until the exact report path, size, modified time, readability, and truthful Recorder-overflow status are confirmed in the live installation.

## Integration health and diagnostics
- [x] Local-only, read-only diagnostics and privacy boundary documented.
- [x] Weekly/monthly report scheduling and local report storage implemented (existing project baseline).
- [x] Report publication and focused-prompt recovery mechanisms implemented and tested in repository suite (verify current CI on exact head before future release).
- [x] Classification review and missing-entity grace-period behavior implemented and documented.
- [x] Availability history, grouping, and user-managed investigations implemented (existing project baseline).
- [x] Report verification and Recorder-overflow preservation behavior exercised in user's live environment (last known verified report snapshot).
- [x] Rechecked integration main CI and beta.18 tag target: main/tag commit `ed2d3f928cd795ff337ff548910085b809487631`; main push run `47755712309` passed. Run `52230239879` was on the documentation branch at the same base commit, not main. Manifest/tag version mismatch remains a next-release correction.
- [x] Confirmed beta.18 release notes and manifest: GitHub published beta.18 on 2026-12-07; its tag targets `ed2d3f928cd795ff337ff548910085b809487631`, but manifest version is beta.16.
- [ ] Continue safe HA OS regression coverage; do not run destructive/fault-injection tests on production.

## Card consistency audit
- [x] Correct card README explanation of supporting detail/page entities and 100-visible/1,000-retained event window; distinguish beta.27's absent-sensor fallback from PR #22's proposed empty-array fallback, action-specific explanations, and expandable behavior; document availability and user-investigation event types. Latest README commit `0695a247728194da0dad09963f07b3236c70be4a`; PR #23's prior head `501cb2fc101f0520af0838f7538fc4c7c3d15bdf` passed push run `52240156468` and pull_request run `52240163898`. The current handbook/status head `a21472250be001fd2a1fd00e79e2954818745de4` passed push run `52243410111` and pull_request run `52243416023`.
- [x] Update PR #22 fixture to use `became_unavailable`; cover all six availability-transition explanations and all six investigation start/status explanations, initially collapsed markup, expansion/collapse state across redraws, one-at-a-time grouping, absent/empty sensor fallback, malformed events, unknown actions, stable event identity, accurate renamed-sensor empty-state guidance, total-retained versus visible-window wording, and actual paginated detail-page sensor fallback. Initial History implementation head `c04f93edc9259e795cad10ab73252d0a5bc4b4ce` passed push run `52239688736` and pull_request run `52239695675`. The follow-up retained-count consistency correction is on current head `2b9b11f285006f1f5ba3a5aa3ad12c8f1e0b6590`; push run `52243548129` and pull_request run `52243557420` both passed.
- [x] Extend PR #22 History empty-state handling so a positive retained-event count is not described as zero retained events when event rows are unavailable from both the dedicated sensor and Health Overview; reconcile temporary count disagreement by retaining the larger valid source count; add regression tests for both source configurations and count disagreement. Live representative-event testing remains separate.
- [ ] Live-test PR #22 after a separately approved release; do not infer phone behavior from CI.
- [ ] If approved, merge integration PR #26 before integration handbook PR #24: PR #24 documents `sensor.diagnostic_report_verification` as the Health Overview detail entity, and PR #26 makes the source match that confirmed entity-registry ID. Then merge integration PR #24 before card handbook PR #23 because PR #23 links to the integration handbook. Merge card PR #22 before card handbook PR #23 so the README's empty-array fallback and expandable History behavior are implemented before the documentation describes them as available. Obtain explicit approval for each merge; this is a dependency order, not authorization.

## Lovelace card
- [x] Six-view card installed and user-tested at beta.27.
- [x] Previous card scrolling regression fixed and user-confirmed.
- [x] Beta.27 validation workflow passed for release commit `518078d05f508bfd091e2de52394844aa8c4fcc3`.
- [x] PR #22 latest-head validation: push run `52243548129` and pull_request run `52243557420` passed on `2b9b11f285006f1f5ba3a5aa3ad12c8f1e0b6590`, including availability and investigation action explanations, the corrected empty-state helper, and cross-source retained-count reconciliation.
- [x] Review PR #22 event field handling against the integration's current six availability actions and its user-investigation actions `investigation_started` plus `investigation_status_needs_review`, `investigation_status_investigating`, `investigation_status_waiting`, `investigation_status_resolved`, and `investigation_status_expected`; the PR uses the current event schema. Live representative-event validation remains open.
- [ ] Obtain explicit user approval before merging PR #22.
- [ ] After merge, decide separately whether to publish next beta.
- [ ] User to install approved card beta and confirm tapping expands event and only one event stays open.
- [ ] Add user-facing release notes and update card README for the new interaction after release.

## Cross-repository integration
- [ ] Keep integration history event schema and card rendering synchronized.
- [ ] Verify behavior when the optional history sensor is missing or has malformed/empty events.
- [ ] Verify event action labels, timestamps, entity ID lists, and notes with representative real events.
- [ ] Verify report verification remains independent of History UI changes.
- [ ] Keep integration/card minimum compatible versions documented.

## Release gates
- [ ] Required automated tests pass on exact release commit.
- [ ] HACS/Marketplace metadata validation passes.
- [ ] No unresolved regression or privacy/safety issue.
- [ ] Live Home Assistant test plan updated and user test completed where required.
- [ ] User explicitly approves merge.
- [ ] User separately approves release/publication.

- [x] Deep persistence audit: normalize availability events newest-first, skip malformed records, retain the 1,000 newest valid records, then restore append order. Added regression coverage for malformed tail entries that previously displaced valid retained events.


## Dashboard control-to-storage audit
- [x] Trace the entity-classification review selector, target text helper, Apply button, coordinator persistence methods, and service-side validation.
- [x] Identify and correct the single-record update path: PR #29 calls the explicit single-entity coordinator method for one selected entity while keeping multi-entity writes on the protected create-only bulk path.
- [x] Synchronize the review selector's active target list and clear stale targets after removal; add regression tests for single/bulk routing, stale selection replacement, and removal cleanup.
- [x] Update `docs/DASHBOARD.md` to distinguish editing one existing classification from create-only bulk classification.
- [x] Confirm all required CI jobs pass on exact PR #29 head `08e480ef9e504a668adef3a7a6226d37b33eb1c1`: push run `52247778353` passed Python syntax/unit tests, Home Assistant hassfest, and HACS validation.
- [ ] After separately approved installation/release, verify on the live HA dashboard that a saved classification can be edited and that switching from a previous bulk target list affects only the newly selected entity.


## Unavailable-investigation control audit
- [x] Trace persistent-group selection through current-group revalidation, coordinator persistence, and refresh.
- [x] Trace manual entity input and confirm current `unavailable` state is checked both when entered and again when the action runs; distinguish the one-entity dashboard control from the multi-entity service.
- [x] Trace status validation, note handoff, persistence, history events, waiting reminders, and resolved/expected semantics.
- [x] Correct dashboard documentation labels to match the source entity names: **Unavailable Group to Investigate**, **Start Unavailable Investigation**, **Unavailable Entity to Investigate**, and **Start Manual Unavailable Investigation**.
- [x] Add focused tests for the manual text control and button path, including a state transition between entry and press and persistence failure behavior. `tests/test_manual_unavailable_controls.py` covers invalid/non-unavailable selection, recovery between entry and press, Store-save failure without partial state publication, and successful record/event persistence. The harness uses lightweight HA stubs and compiles production coordinator methods from AST nodes; this is focused unit coverage, not full HA runtime validation. Exact-head PR #24 push run `52319419429` and pull_request run `52319424236` passed on `92ee40e2e419886969830a140d35437f61e47742`.
- [ ] Verify the group/manual/status workflows in live Home Assistant after separately approved installation/release.


## Focused repair-prompt lifecycle audit
- [x] Trace focused prompt selection and latest-report plan-ID validation at both selector and coordinator/helper layers.
- [x] Trace prompt path sanitization, pending-marker/write/Store-save/finalize sequence, cancellation cleanup, startup reconciliation, retained-history preservation, and report-directory path verification. No confirmed defect found in the inspected path; lifecycle tests and docs are recorded on PR #24's current branch.
- [x] Add failure-path regression tests for Store-save failure plus startup reconciliation, write failure after marker creation, and commit-marker cleanup failure. Existing retention tests already cover preservation of Store-referenced prompts and pending transactions. Added in commit `1885804a26b29cbe64f3443649b5ff26ec613812`; final PR #24 head `92ee40e2e419886969830a140d35437f61e47742` passed both exact-head workflows. These were coverage gaps, not confirmed runtime defects.
- [ ] Run the focused and full integration test suites on the resulting exact code head, then record exact-head push and pull_request CI separately.
- [ ] Validate focused-prompt generation, history update, file verification, and restart recovery in a controlled HA OS test before claiming live behavior. Do not use destructive/fault-injection tests on production.


## Follow-up gates — 2026-12-28
- [x] Recheck PR #24 after the HACS-only pull_request failure on prior head `09a85cca8640f159d5f6633ca8728cc6f64b5328`: the next exact-head push run `52318551497` and pull_request run `52318557424` both passed, including HACS. The cause of the transient prior failure remains unknown; no manifest change or validation bypass was made.
- [x] Add manual unavailable-investigation text/button boundary tests for current-state rejection, recovery between text entry and button press, Store-save failure with no partial in-memory publication, and successful record/event commit. Added in `tests/test_manual_unavailable_controls.py` (commits `03f58b64cbc9880d7199455a291fe3b54088b91c`, `9245be85e1a0fda9cf6ab40a10cdd4c36b4ba40d`). The final exact-head push run `52319419429` and pull_request run `52319424236` passed on PR #24 head `92ee40e2e419886969830a140d35437f61e47742`.
- [x] Re-run exact-head push and pull_request CI after the handbook/test updates: `52319419429` and `52319424236` both passed on PR #24 head `92ee40e2e419886969830a140d35437f61e47742`. Keep live HA validation as a separate gate.

- [x] Run the new manual unavailable-investigation boundary tests on exact-head push and pull_request CI. Both workflows passed; the test harness compiles production coordinator methods from AST and stubs Home Assistant platform classes, validating those method boundaries but not full HA runtime integration.

- [x] Confirm latest manual unavailable-control tests pass after correcting the entity-registry stub and listener-update expectations. Prior attempts failed only in the new test harness; production code was not changed. Both exact-head workflows passed after the final handbook update.


## Exact-head continuation reconciliation — 2026-12-28
- [x] Recheck integration handbook PR #24 exact head `6159719255cfaa6d30585763ece41eae3b3f3d54`: push `52320112425` and pull_request `52320125980` passed. A subsequent status/checklist documentation commit requires fresh exact-head CI.
- [x] Recheck card handbook PR #23 exact head `991ab942f6089f399f9e4d74d9dcfd2344470add`: push `52321853656` and pull_request `52321867315` passed. This supersedes earlier PR #23 head/run entries; PR remains open and unmerged.
- [x] Reconfirm card History PR #22 exact head `2b9b11f285006f1f5ba3a5aa3ad12c8f1e0b6590`: push `52243548129` and pull_request `52243557420` passed; actual phone expansion behavior remains untested.
- [x] Re-run exact-head push and pull_request CI after the latest handbook reconciliation: integration PR #24 head `ecf846da61988f8a9eee49f343afe58c27d8a907` passed push `52322522547` and pull_request `52322532005`; card PR #23 head `d33daa4d0e00cb2d1e36095fb578b8cee1bb6bf9` passed push `52322530755` and pull_request `52322540208`.
- [ ] Continue to defer dashboard entity-ID changes until the actual HA entity registry is checked; entity-registry preservation can retain legacy IDs despite current source names/unique IDs.


## Entity inventory/dashboard reference audit — 2026-12-28
- [x] Recount source entity definitions: 50 explicit sensors + 10 generated repair-plan page sensors = 60; 11 selects, 4 text entities, 4 buttons. Counts agree with the handbook.
- [x] Compare dashboard IDs with current friendly-name-derived candidates. Keep legacy-prefixed IDs unchanged until verified against the actual HA entity registry.
- [x] Verify Health Overview report-verification detail reference correction is isolated in integration PR #26, with regression test; retain dependency #26 before #24.
- [ ] Verify legacy dashboard entity IDs against the user's live HA entity registry; source inspection cannot establish preserved registry IDs.
- [ ] Re-run exact-head push and pull_request CI after this documentation update.


## Report verification phone-dashboard acceptance — 2026-12-28
- [x] Trace report verification through verifier, coordinator refresh, dedicated sensor, Recorder overflow fallback, and focused tests.
- [x] Confirm no preservation claim is made from a stored path alone; report verification must be successful.
- [x] Add a phone-friendly dashboard status card showing verification state, path, size, UTC modification time, error, and archive-member checks; only verified + exists + readable is presented as confirmed.
- [ ] Validate the new dashboard template on live Home Assistant OS/mobile UI, including missing/unreadable report states and Recorder-overflow warning.
- [x] Re-run exact-head push and pull_request CI after the dashboard documentation update: PR #24 head `77f1692e9d98be5b04ea4e9dfedc618e5bc56eea`, push `52325256658` and pull_request `52325262726` both passed all three jobs (Python syntax/unit tests, hassfest, HACS).
- [ ] Keep issue #7 open until live acceptance criteria are confirmed.


## Latest exact-head validation checkpoint — 2026-12-28

- [x] Reconcile live PR metadata for integration #24/#26 and card #22/#23; all remain open and unmerged.
- [x] Verify integration PR #24 head `d4a840d6ce97be36fd502566d8e757a8933a1005`: push `52323541821` and pull_request `52323549938` both passed.
- [x] Verify integration PR #26 head `fcc762136c9dc6d04ffb716b354c0793bea0f561`: push `52233441492` and pull_request `52233455493` both passed; PR remains draft.
- [x] Verify card PR #22 head `2b9b11f285006f1f5ba3a5aa3ad12c8f1e0b6590`: push `52243548129` and pull_request `52243557420` both passed.
- [x] Verify card PR #23 live head `14f644132e37e41213efcebdbee406ac4570a2cd`: push `52322778107` and pull_request `52322791558` both passed. Treat older head/run entries and stale PR-body validation text as historical until rechecked.
- [ ] Complete live HA OS/mobile acceptance: entity-registry IDs, report-verification panel, Recorder overflow, History tap-to-expand, classification and unavailable-investigation controls, focused-prompt generation/restart recovery, and beta.18 regression.
- [ ] Keep issue #7 open until its live acceptance criteria are verified.
- [ ] Do not merge or publish without separate explicit user approval.


## Exact-head continuation validation — 2026-12-28 (latest)
- [x] Verify integration PR #24 exact head `77f1692e9d98be5b04ea4e9dfedc618e5bc56eea`: push `52325256658` and pull_request `52325262726` passed; inspected all six jobs across both runs.
- [x] Reconfirm the user's live entity-registry result for `sensor.diagnostic_report_verification`; this single entity check is complete.
- [x] Reconcile current PR #26, #22, and #23 metadata and exact-head CI; all remain open/unmerged and their previously recorded exact-head workflows passed.
- [ ] Validate the Diagnostic Report Verification dashboard card on the live phone UI, including missing/unreadable and Recorder-overflow states.
- [ ] Verify the remaining legacy-prefixed dashboard entity IDs and the History sensor ID against the live entity registry.
- [ ] Keep issue #7 open until its live acceptance criteria are met.
- [ ] Obtain separate explicit approval before any merge or release.


## Live entity-registry validation — 2026-12-28
- [x] User confirmed **Diagnostic Report Verification** is `sensor.diagnostic_report_verification` in the live HA entity registry. This closes only that entity-ID check.
- [x] User confirmed **Unavailable Entity History Events** is `sensor.unavailable_entity_history_events` in the live HA entity registry. This matches the card's default `history_entity`; no override or rename is needed. Live History rendering, pagination, tap-to-expand, and redraw behavior remain untested.
- [x] Integration PR #24 exact head `eca4bb742b4858fd7761b9f454290ecc23c33a18`: push run `52325582594` and pull_request run `52325593528` both passed all three jobs (Python syntax/unit tests, Home Assistant hassfest, HACS validation).
- [ ] Verify remaining legacy-prefixed dashboard entity IDs against the live entity registry; do not rename any registry IDs or dashboard references without confirming actual IDs.
- [ ] Validate the report-verification card on phone for verified, missing, unreadable, corrupt/incomplete, and Recorder-overflow states.
- [ ] Validate card PR #22 History loading, pagination, tap-to-expand, and stable expansion after redraw on the installed card after a separately approved release.


## Selected Investigation registry confirmation — 2026-12-28
- [x] User confirmed the live entity-registry ID for **Selected Investigation** is `sensor.selected_investigation`; the integration source unique ID and friendly name match.
- [x] Replace the old `sensor.home_assistant_health_manager_selected_investigation` dashboard entity and template references with `sensor.selected_investigation` in `docs/DASHBOARD.md`.
- [ ] Continue verifying other legacy-prefixed dashboard IDs individually; do not infer or rename them from source names.
- [ ] Re-run exact-head push and pull_request CI after the dashboard/status/checklist documentation updates.


## Focused prompt selector registry confirmation — 2026-12-28
- [x] User confirmed the live entity ID is `select.generate_focused_repair_prompt`; integration source confirms the Generate Focused Repair Prompt selector.
- [x] Updated the dashboard example to use the confirmed entity ID.
- [ ] Verify remaining legacy-prefixed dashboard IDs individually; do not infer entity-registry IDs from source names.
- [ ] Re-run exact-head push and pull_request CI after these documentation updates.


## Investigation selector registry confirmation — 2026-12-28
- [x] User confirmed **Investigation to Update** is `select.investigation_to_update` in the live Home Assistant entity registry.
- [x] Updated `docs/DASHBOARD.md` to use the confirmed ID instead of the legacy-prefixed example.
- [ ] Verify remaining legacy-prefixed dashboard entity IDs individually; do not infer registry IDs from source names.
- [ ] Re-run exact-head push and pull_request CI after this dashboard/status/checklist update.


## Investigation Status selector registry confirmation — 2026-12-28
- [x] User confirmed **Investigation Status** is `select.investigation_status` in the live Home Assistant entity registry.
- [x] Updated `docs/DASHBOARD.md` to use the confirmed ID instead of the legacy-prefixed example.
- [ ] Verify remaining legacy-prefixed dashboard entity IDs individually; do not infer registry IDs from source names.
- [ ] Re-run exact-head push and pull_request CI after this dashboard/status/checklist update.


## Unknown Entity to Classify selector registry confirmation — 2026-12-28
- [x] User confirmed **Unknown Entity to Classify** is `select.unknown_entity_to_classify` in the live Home Assistant entity registry.
- [x] Updated `docs/DASHBOARD.md` to use the confirmed ID instead of the legacy-prefixed example.
- [ ] Verify remaining legacy-prefixed dashboard entity IDs individually; do not infer registry IDs from source names.
- [ ] Re-run exact-head push and pull_request CI after this dashboard/status/checklist update.


## Entity classification review selector registry confirmation — 2026-12-28
- [x] User confirmed **Entity classification to review** is `select.entity_classification_to_review` in the live Home Assistant entity registry.
- [x] Updated `docs/DASHBOARD.md` to use the confirmed ID instead of the legacy-prefixed example.
- [ ] Verify remaining legacy-prefixed dashboard entity IDs individually; do not infer registry IDs from source names.
- [ ] Re-run exact-head push and pull_request CI after this dashboard/status/checklist update.


## Confirm classification review control registry confirmation — 2026-12-28
- [x] User confirmed **Confirm selected classification review** is `select.confirm_entity_classification_review` in the live Home Assistant entity registry.
- [x] Updated `docs/DASHBOARD.md` to use the confirmed ID instead of the legacy-prefixed example.
- [ ] Verify remaining legacy-prefixed dashboard entity IDs individually; do not infer registry IDs from source names.
- [ ] Re-run exact-head push and pull_request CI after this dashboard/status/checklist update.


## Classification value selector registry confirmation — 2026-12-28
- [x] User confirmed **Classification value to apply** is `select.entity_classification_value` in the live Home Assistant entity registry.
- [x] Updated `docs/DASHBOARD.md` to use the confirmed ID instead of the legacy-prefixed example.
- [ ] Verify remaining legacy-prefixed dashboard entity IDs individually; do not infer registry IDs from source names.
- [ ] Re-run exact-head push and pull_request CI after this dashboard/status/checklist update.


## Entity IDs to Classify text entity-registry confirmation — 2026-12-28
- [x] User confirmed **Entity IDs to Classify** is `text.entity_id_to_classify` in the live Home Assistant entity registry.
- [x] Updated `docs/DASHBOARD.md` to use the confirmed ID instead of `text.home_assistant_health_manager_entity_classification_target`.
- [ ] Verify remaining legacy-prefixed dashboard entity IDs individually; do not infer registry IDs from source names.
- [ ] Re-run exact-head push and pull_request CI after this dashboard/status/checklist update.


## Entity Classification Reason text entity-registry confirmation — 2026-12-28
- [x] User confirmed **Entity Classification Reason** is `text.entity_classification_reason` in the live Home Assistant entity registry.
- [x] Updated `docs/DASHBOARD.md` to use the confirmed ID instead of `text.home_assistant_health_manager_entity_classification_reason`.
- [ ] Verify remaining legacy-prefixed dashboard entity IDs individually; do not infer registry IDs from source names.
- [ ] Re-run exact-head push and pull_request CI after this dashboard/status/checklist update.


## Apply Entity Classification registry confirmation — 2026-12-28
- [x] User confirmed **Apply Entity Classification** is `button.apply_entity_classification` in the live Home Assistant entity registry.
- [x] Updated `docs/DASHBOARD.md` to use the confirmed ID instead of `button.home_assistant_health_manager_apply_entity_classification`.
- [ ] Verify remaining legacy-prefixed dashboard entity IDs individually; do not infer registry IDs from source names.
- [ ] Re-run exact-head push and pull_request CI after this dashboard/status/checklist update.
- [ ] Validate the classification action live; entity-ID confirmation does not prove the action's behavior.


## Remove Entity Classification registry confirmation — 2026-12-28
- [x] User confirmed **Remove Entity Classification** is `button.remove_entity_classification` in the live Home Assistant entity registry.
- [x] Updated `docs/DASHBOARD.md` to use the confirmed ID instead of `button.home_assistant_health_manager_remove_entity_classification`.
- [ ] Verify remaining legacy-prefixed dashboard entity IDs individually; do not infer registry IDs from source names.
- [ ] Re-run exact-head push and pull_request CI after this dashboard/status/checklist update.
- [ ] Validate classification removal live; entity-ID confirmation does not prove action behavior.


## Exact-head CI confirmation — 2026-12-28
- [x] Verify PR #24 head `ed74930e4c59bcea277a6d9629909c0b38afa95e`: push run `52330634991` and pull_request run `52330637990` completed successfully.
- [x] Inspect all six jobs; Python syntax/unit tests, Home Assistant hassfest, and HACS validation passed in both workflows.
- [ ] Re-run and inspect exact-head CI after any subsequent documentation updates.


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
- [x] User confirmed live `sensor.repair_investigations` attributes: `investigations`, `status_counts`, `retained_limit`; two investigation records; status counts `in_progress: 1` and `prompt_generated: 1`; retained limit 50. Both records shown report prompt verification as verified, existing, and readable.
- [x] User confirmed live `select.classification_review_interval` state `90` and options `manual`, `30`, `60`, `90`. This matches the source contract; whether 90 is explicitly stored or the default is not established.
- [ ] Validate the actual Lovelace dashboard rendering on the phone; Developer Tools state inspection is not a dashboard rendering test.
- [ ] Validate classification review workflow behavior separately; selector state/options confirmation does not test review actions.
- [x] Recheck PR #24 exact-head push and pull_request CI at `7b3bc347d37efe69ed787351a54711f53a3362ea`: runs `52331491861` and `52331494668` both passed all three jobs and all steps.
- [ ] Keep PR #24 open and unmerged absent separate explicit approval.


## Repair History beta.28 live validation — 2026-12-28
- [x] Publish the approved card release `v0.1.0-beta.28` from merge commit `1ffb3c03597022bcc3b67be4b64804d665d3f373`; release URL: https://github.com/kraroed/lovelace-home-assistant-health-manager-card/releases/tag/v0.1.0-beta.28.
- [x] Verify exact release-commit card CI run `52338073808` passed JavaScript syntax, Node tests, HACS metadata JSON, and HACS plugin validation.
- [x] User installed card `0.1.0-beta.28` and confirmed the Repair History tab renders in the live Home Assistant dashboard.
- [x] User confirmed both focused repair records are visible and statuses are correct: `integration_idaho_falls_snow` (`prompt_generated`) and `integration_home_assistant_health_manager` (`in_progress`).
- [ ] Validate Repair History empty-sensor, empty-record, malformed-record, and long-list states separately; the live test above covers the two current records only.
- [ ] Validate the separate availability History expandable-event behavior after card PR #22 is merged and a released build is explicitly approved.


## Dashboard Repair History documentation consistency — 2026-12-28
- [x] Remove the obsolete standalone Markdown card for focused repair-prompt history from the PR #24 handbook branch's `docs/DASHBOARD.md`.
- [x] Direct users to the custom card's dedicated Repair History view; no separate Markdown or Entities card is required.
- [ ] Recheck integration PR #24 mergeability and exact-head CI after reconciling merged PR #30's dashboard change.


## Latest cross-repository validation checklist — 2026-12-28
- [x] User confirmed live card `0.1.0-beta.28` Repair History tab is present, both records are visible, and statuses are correct.
- [x] Card PR #22 feature branch now carries the beta.28 Repair History implementation, default entity ID, seven-view test, beta.28 version constant, and HACS `render_readme: true` manifest setting.
- [ ] Confirm exact-head PR #22 push run `52348537801` completes successfully; it was queued/in progress at the latest check. The prior run `52348326108` failed only the HACS plugin validation because the manifest lacked `render_readme: true`; that manifest has since been corrected.
- [ ] Resolve card PR #22's one-commit-behind/diverged state and GitHub `mergeable: false` before any merge.
- [ ] Resolve card PR #23's one-commit-behind/diverged state and GitHub `mergeable: false` before any merge. Its latest exact-head push run `52348158812` passed; no pull_request-event run was returned.
- [ ] Keep the expandable availability History phone test open until a separately approved release is installed and the user confirms tap-to-expand, one-at-a-time behavior, event details, and redraw persistence.
- [x] Reconfirm integration PR #26 exact-head push/pull_request checks passed; it is the source correction dependency for handbook PR #24.
- [x] Reconfirm integration handbook PR #24 exact-head push/pull_request checks passed; PR #24 remains open and mergeable.
- [ ] Obtain explicit user approval before each PR merge or new release. Do not change Home Assistant configuration/runtime state without separate approval.


## Merge execution — 2026-12-28
- [x] User authorized continuation of the documented merge sequence with “Continue to merge.”
- [x] Integration PR #26 moved from draft to ready and was squash-merged after both exact-head workflows passed. Merge commit: `a040587caa925b1fbbca39e2d319ddadc040d239`.
- [ ] Update PR #24 documentation to record #26 as merged; obtain fresh exact-head push and pull_request CI before merge.
- [ ] Reconcile card PR #22 and #23 branch divergence before merge; both currently report `mergeable: false`.
- [ ] After each branch synchronization, recheck exact-head push and pull_request workflows and live mergeability before merging.
- [ ] Do not publish a new card release or change Home Assistant runtime/configuration as part of this merge sequence without separate approval.


## Final approved merge sequence — 2026-12-28
- [x] Integration PR #26 merged as `a040587caa925b1fbbca39e2d319ddadc040d239`; both exact-head push and pull_request CI passed.
- [x] Integration handbook PR #24 merged as `46f1fcf2427a5dc02da8b654141938a666739a53`; exact-head push `52350148581` and pull_request `52350152237` passed.
- [x] Card expandable History PR #22 merged as `0a9a847091f8f166c8a56471170050f07474c2cd`; exact-head push `52350418693` and pull_request `52350428805` passed, including all 63 Node tests and HACS validation.
- [x] Card documentation PR #23 merged as `2c6a7b38a1a44879ef5179e57b6ad4b4b84fd252`; exact-head push `52350748579` and pull_request `52350756933` passed, including all 31 Node tests and HACS validation.
- [x] Verify integration post-merge push run `52350337734` passed.
- [ ] Verify card post-merge push run `52350936105` completes successfully; all eight validation steps had passed and only final cleanup was still in progress at the last poll.
- [ ] Obtain separate explicit approval before publishing a card release containing expandable availability History.
- [ ] After an approved release is installed, obtain live phone confirmation of tap-to-expand, one-at-a-time behavior, action explanations, and expansion persistence across redraws.
- [x] Confirm no Home Assistant configuration/runtime changes were made during the merge sequence.


## Final live merge-state reconciliation — 2026-12-28
- [x] Integration PR #28 merged as `2da4fad88214ef27cba3ded306dd369c5becd494`; exact-head push and pull_request workflows passed.
- [x] Integration PR #29 merged as `38c0942622ae128373990135f94480b385c48858`.
- [x] Integration status PR #31 merged as `06d8948bc408be96e42697aaf88c76e726404513`; exact-head push `52351130140` and pull_request `52351163187` passed.
- [x] Integration main post-merge push `52351740915` passed. The earlier PR #28 post-merge HACS-only failure `52351484943` did not reproduce on this later main run; no manifest changes or validation bypasses were made.
- [x] Card status PR #25 merged as `ff0984bb35f2ad2d7889f87cf55c318956f24d21`; push `52351137458` and pull_request `52351169873` passed, with the PR-context HACS job succeeding on retry.
- [x] Card main post-merge push `52351582711` passed.
- [x] Integration PR #25 and #27 were subsequently approved, validated on synchronized exact heads, and merged.
- [ ] Obtain separate approval before publishing a release containing expandable availability History.
- [ ] After approved release installation, validate expandable History on the user's phone.
- [x] No Home Assistant configuration/runtime changes were made.


## Final continued-merge checklist — 2026-12-28
- [x] Integration PR #25 merged as `393e97fabe80de80ba7c87d225ab8fcca049eb50`; exact-head push `52351965479` and pull_request `52351972728` passed.
- [x] Integration PR #27 merged as `3697c2912bae631719c0fa7be87b3f6caef2bb9f`; exact-head push `52351777667` and pull_request `52351785417` passed.
- [x] Integration PR #28 merged as `2da4fad88214ef27cba3ded306dd369c5becd494`; exact-head push `52245070267` and pull_request `52245073049` passed.
- [x] Integration PR #29 merged as `38c0942622ae128373990135f94480b385c48858`; exact-head push `52351534378` and pull_request `52351543083` passed.
- [x] Integration main post-merge run `52352243305` passed.
- [x] No open PRs remain in either repository at this reconciliation.
- [ ] Investigate card main HACS plugin validation failure `52352271147`; do not alter the valid-looking manifest or bypass validation until the failure is reproduced and explained.
- [ ] Obtain separate approval before publishing a card release containing expandable availability History.
- [ ] After approved release installation, validate expandable History on the user's phone.
- [x] No Home Assistant configuration/runtime changes were made.

## Authoritative post-merge checklist — 2026-12-28

### Merge and CI state
- [x] All previously open integration PRs are merged; live GitHub reports zero open PRs.
- [x] Integration PR #25, #27, #28, and #29 merged; their exact-head push and pull_request workflows passed.
- [x] Integration PR #31 and #32 merged; PR #33 merged as 630fda813414bf1906730dcc25cd4689c08c7389 after exact-head push/pull_request runs 52352578695 / 52352589186 passed.
- [x] Integration main push run 52352724878 passed Python syntax/unit tests, hassfest, and HACS validation.
- [x] All previously open card PRs are merged; live GitHub reports zero open PRs.
- [x] Card PR #22 expandable History and PR #23 documentation merged; card PR #24 Repair History, #25 status, and #26 reconciliation merged.
- [x] Card main push run 52352271147 passed JavaScript syntax, all 63 Node tests, HACS metadata JSON, and HACS plugin validation.

### Remaining release/live gates
- [x] User confirmed beta.28 Repair History tab, both records, and correct statuses.
- [ ] Do not publish an expandable-History card release without separate explicit approval.
- [ ] After an approved release is installed, ask the user to validate tap-to-expand, one-at-a-time behavior, action explanations, and expansion persistence across redraws on their phone.
- [ ] Perform a fresh integration beta.18 regression pass in live HA OS before the next integration release; last reported installed version is beta.18.
- [ ] Continue the deep source/contract/privacy/persistence consistency audit and document any correction with tests and exact-head CI.
- [x] No Home Assistant configuration/runtime changes were made.


## Dashboard documentation regression correction — 2026-12-28
- [x] Confirmed in current sensor.py that unavailable_investigation_groups belongs to sensor.unavailable_details and integration_attention_domains belongs to sensor.integration_details.
- [x] Restored the detail-sensor references in docs/DASHBOARD.md. A later merge of the single-entity classification documentation from PR #29 had reintroduced a stale copy of docs/DASHBOARD.md and unintentionally reverted the earlier PR #30 removal and the detail-sensor references.
- [x] Removed the standalone focused Repair History Markdown panel again; the native dashboard guide now directs users to the custom card's Repair History view, consistent with the user's preference.
- [x] Added tests/test_dashboard_documentation.py to guard the data-source ownership and no-standalone-Repair-History contract.
- [ ] Verify the new tests and full integration CI on the exact PR head; merge remains subject to the user's approval.
- [ ] Continue the separate live registry check for sample entity IDs; do not rename entities based on documentation defaults.



## Live entity-ID evidence reconciliation — 2026-12-28
- [x] Record the five detail-sensor IDs explicitly observed live on 2026-11-24: sensor.unavailable_details, sensor.unknown_details, sensor.integration_details, sensor.investigation_details, and sensor.diagnostic_details.
- [x] Record select.investigation_status as explicitly observed live on 2026-11-19.
- [x] Record sensor.repair_investigations as explicitly observed live on 2026-11-25 and reconfirmed with attributes on 2026-12-28.
- [x] Record sensor.diagnostic_report_verification as explicitly observed live on 2026-12-05 and reconfirmed on 2026-12-28.
- [ ] Confirm sensor.unavailable_entity_history_events and remaining focused-investigation/classification control IDs in the live entity registry before treating dashboard examples or card defaults as installation-specific facts.
- [ ] Correct only the documented sample IDs that are demonstrably wrong; never rename existing user entities merely to match examples.


## Persistent-notification restart recovery — 2026-12-28
- [x] Confirmed source-level restart mismatch: Home Assistant's persistent-notification collection is runtime memory, while Health Manager delivery fingerprints persist in local Store.
- [x] Add independent startup-reconciliation flags for classification-review and unavailable-investigation notifications.
- [x] Recreate due notifications on first startup refresh even when fingerprints match.
- [x] Create with stable notification IDs before saving delivery metadata; retain retry eligibility if creation or Store persistence fails.
- [x] Document at-least-once delivery and startup reconciliation behavior in `docs/ARCHITECTURE.md`.
- [x] Add architecture regression assertions for startup flags and notification-before-Store-save ordering.
- [x] Run exact-head integration CI and inspect all jobs; push run 1469 and pull-request run 1470 both passed syntax/unit tests, hassfest, and HACS validation (release-tag check skipped as expected).
- [x] Add `tests/test_notification_reconciliation.py` using production coordinator methods and controlled notification/Store fakes; cover startup recreation, deduplication, create failures, Store-save failures, stable-ID retries, independent paths, and disabled-notification dismissal.
- [ ] Validate restart recreation in live HA OS; no runtime restart or configuration changes have been performed as part of this source change.
