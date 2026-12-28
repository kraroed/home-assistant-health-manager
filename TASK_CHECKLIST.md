# Project task checklist

Update this checklist as work is completed. Link the relevant PR, commit, CI run, release, or user confirmation. Do not mark a task complete based on intent alone.

## Project documentation and governance
- [x] Define shared scope and safety commitments in `PROJECT_SCOPE.md`.
- [x] Establish continuation and evidence rules in `AGENTS.md`.
- [x] Record current repositories, installed versions, known state, and active PR in `CURRENT_STATUS.md`.
- [x] Establish roadmap and development workflow.
- [ ] Refresh integration README's beta/release references against current tags and actual installed beta.18.
- [ ] Refresh `docs/HA_OS_TEST_CHECKLIST.md` so beta.15 historical notes cannot be mistaken for the current test candidate.
- [ ] Add a clear handbook index to both repository READMEs and cross-link the repositories.
- [ ] Reconcile current integration tests/CI/release tags and update exact references.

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
