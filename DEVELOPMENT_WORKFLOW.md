# Development workflow

## 1. Refresh project state
At the start of every continuation:
1. Read `AGENTS.md`, `PROJECT_SCOPE.md`, `CURRENT_STATUS.md`, `TASK_CHECKLIST.md`, `ROADMAP.md`, and this file.
2. Read the relevant integration/card README and architecture/test documentation.
3. Inspect live GitHub default branches, current HEADs, open PRs, branches, tags/releases, and recent CI runs.
4. Reconcile any mismatch between docs, repository state, installed user versions, and earlier conversation notes.
5. State the next bounded task before editing.

## 2. Implement
- Choose the repository that owns the behavior. Cross-repository changes should be split into independently reviewable PRs.
- Create a focused branch from the current intended base.
- Inspect source, tests, schema/contracts, and existing UI behavior before editing.
- Make the smallest coherent change.
- Add/update tests for normal, empty, malformed, and boundary cases as applicable.
- Update README, architecture, roadmap, checklist, and release notes when their facts change.
- Never mix unrelated refactors into a feature branch.

## 3. Validate
For integration changes:
- Python syntax/compile checks.
- Full pytest suite.
- Home Assistant hassfest.
- HACS integration validation.
- Relevant focused tests.
- Safe live Home Assistant OS validation when behavior depends on Home Assistant runtime, entities, Recorder, storage, or Marketplace.

For card changes:
- JavaScript syntax check.
- Node test suite.
- HACS metadata JSON validation.
- HACS plugin validation.
- Live Lovelace test on the user's installed Home Assistant for interaction, responsive layout, scroll, and actual entity data.

CI is evidence only for the exact commit and workflow run that passed. Record SHA and run URL. A passing card CI does not prove integration behavior, and neither CI suite replaces live HA OS testing.

## 4. Review and approval
- Open a PR with purpose, scope, implementation details, tests, and remaining live-test requirements.
- Keep the PR unmerged until the user explicitly approves.
- Never merge or publish because CI passed alone.
- If a PR's scope or status changes, update `CURRENT_STATUS.md` and `TASK_CHECKLIST.md`.

## 5. Release and live validation
- Obtain separate user approval before creating/publishing a release.
- Confirm version, tag, target commit, release notes, HACS/Marketplace metadata, and compatibility requirements.
- Give the user concise phone-friendly installation steps.
- Ask for one concrete live result at a time.
- Record what the user actually observed; do not mark untested areas complete.
- Update both repositories' documentation when cross-repository compatibility or behavior changes.

## 6. End-of-response handoff
Every project response must end with:
- A suggested chat title (the assistant cannot rename the chat).
- A complete, copy-ready prompt beginning with “Refresh memory —”.
- The prompt must direct the next conversation to read the handbook first, then relevant source/docs, and reconcile live GitHub state, PRs, CI, releases, and user test evidence before continuing.
