# Project task checklist

Update this checklist as work is completed. Link the relevant PR, commit, CI run, release, or user confirmation. Do not mark a task complete based on intent alone.

## Project documentation and governance
- [x] Define shared scope and safety commitments in `PROJECT_SCOPE.md`.
- [x] Establish continuation and evidence rules in `AGENTS.md`.
- [x] Record current repositories, installed versions, known state, and active PR in `CURRENT_STATUS.md`.
- [x] Establish roadmap and development workflow.
- [x] Refresh integration README's release/status references: beta.18 is the latest published and last user-reported installed baseline; beta.15 results remain historical. Updated on the documentation branch; exact head/CI recorded in `CURRENT_STATUS.md`.
- [x] Refresh `docs/HA_OS_TEST_CHECKLIST.md`: beta.15 installation evidence is explicitly historical; beta.18 is the current reported baseline; entity inventory now distinguishes 60 static sensors from dynamic detail-page sensors. A fresh beta.18 live regression pass remains open.
- [ ] Add a clear handbook index to both repository READMEs and cross-link the repositories.
- [ ] Reconcile current integration tests/CI/release tags and update exact references. The beta.18 tag/manifest mismatch is confirmed; future tag guard PR #25 is open and both CI runs passed on head `75fee6a2e71811a48793dbd89958aa36283c6580`.

## Consistency audit follow-ups
- [ ] Confirm the actual report-verification entity ID in the user's Home Assistant entity registry before changing legacy references. Source friendly name and card default suggest `sensor.diagnostic_report_verification`; integration README and checklist still refer to `sensor.report_verification`, and entity-registry history may preserve an older ID.
- [x] Correct integration README classification control wording to `Entity IDs to Classify (comma-separated)`.
- [ ] Reconcile the integration Health Overview `detail_entities` reference for report verification after the live entity ID is confirmed.
- [ ] Review and merge/release no changes without explicit user approval; PR #25 is a draft workflow-only guard proposal.

## Additional consistency corrections
- [x] Update `docs/ARCHITECTURE.md` to describe the narrowly bounded update-entity attribute allowlist, registry association, and 100-entity cap.
- [x] Remove an unrelated ArcGIS reference accidentally carried into the Home Assistant project scope.
- [x] Update integration README collection limits (100 update entities, 250 integration domains, 20 attention domains), unavailable-investigation controls/services, and Marketplace baseline.
- [x] Add a pending beta.18 regression record to the HA OS checklist; do not reuse beta.15 checkmarks as beta.18 evidence.
- [x] Add card Marketplace installation instructions and clarify supporting entity/page data and History fallback in the card README.
- [x] Align `services.yaml` bulk-classification description with the actual multi-entity schema (PR #27 head `490ba87c42b90481ea81453a0ac2df904f05faa4`; push run `52233785696` and pull_request run `52233791252` passed; merge approval remains separate).

## Integration health and diagnostics
- [x] Local-only, read-only diagnostics and privacy boundary documented.
- [x] Weekly/monthly report scheduling and local report storage implemented (existing project baseline).
- [x] Report publication and focused-prompt recovery mechanisms implemented and tested in repository suite (verify current CI on exact head before future release).
- [x] Classification review and missing-entity grace-period behavior implemented and documented.
- [x] Availability history, grouping, and user-managed investigations implemented (existing project baseline).
- [x] Report verification and Recorder-overflow preservation behavior exercised in user's live environment (last known verified report snapshot).
- [ ] Recheck integration main CI and current beta tag/commit before next release.
- [ ] Confirm integration beta.18 release notes and current manifest/repository state.
- [ ] Continue safe HA OS regression coverage; do not run destructive/fault-injection tests on production.

## Card consistency audit
- [x] Correct card README explanation of supporting detail/page entities and History fallback (PR #23; push run `52233237650` and pull_request run `52233246134` passed on head `d49e235fa3818e36684bd8e64007e4f1191a97e0`).
- [x] Update PR #22 test fixture to use integration action `became_unavailable` and add tests for explanations, details grouping, absent/empty sensor fallback, malformed event collections, and unknown actions. Push run `52233078496` and pull_request run `52233083714` passed on head `b80afc348fa357c28e945a73c4c3eee4dd5b6afb`.
- [ ] Live-test PR #22 after a separately approved release; do not infer phone behavior from CI.

## Lovelace card
- [x] Six-view card installed and user-tested at beta.27.
- [x] Previous card scrolling regression fixed and user-confirmed.
- [x] Beta.27 validation workflow passed for release commit `518078d05f508bfd091e2de52394844aa8c4fcc3`.
- [x] PR #22 head validation passed on push and pull_request workflow runs.
- [ ] Review PR #22 change and verify event field handling against current integration schema.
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
