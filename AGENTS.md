# Project working rules

These rules apply to the Home Assistant Health Manager integration and its companion Lovelace card.

## Source of truth
- Treat the integration repository, card repository, tests, CI, releases, and user-confirmed Home Assistant observations as separate evidence sources.
- At the start of a continuation, read `PROJECT_SCOPE.md`, `CURRENT_STATUS.md`, `TASK_CHECKLIST.md`, `ROADMAP.md`, and `DEVELOPMENT_WORKFLOW.md`; then inspect relevant repository READMEs, architecture docs, tests, branches, pull requests, commits, CI runs, and releases.
- Reconcile live GitHub state before implementation. Do not rely on remembered commit hashes or assume a prior run validates a new commit.
- Record exact repository, branch, commit SHA, PR, release/tag, CI result, and user test result where relevant.
- Memory is a navigation aid, not project evidence. Update this documentation in the same work cycle as meaningful implementation, discovery, test, release, or user-validation changes.

## Change discipline
- Work in focused branches and pull requests. Do not merge, publish, or release without the user's explicit approval.
- Do not overwrite unrelated work. Inspect the current file and branch before editing.
- Keep integration and card changes coordinated but independently reviewable. Document compatibility requirements between versions.
- Do not claim a feature is complete because code exists. Distinguish implemented, automated-tested, CI-passed, installed, and user-validated states.
- Do not claim a test passed unless its exact run and commit are verified.
- Update relevant docs, tests, release notes, and checklists alongside code changes.

## Safety and privacy
- Preserve the integration's local-only, privacy-aware collection model.
- Diagnostics are read-only. Never introduce automatic repair, configuration mutation, device control, restarts, deletion, or dismissal.
- Any future repair execution requires a separate design review, explicit user approval for each action, evidence, impact/risk explanation, and rollback plan.
- Redaction is best-effort; never describe generated reports as guaranteed anonymous or safe to publish.
- Do not expose secrets, tokens, raw logs, raw entity-attribute values, or sensitive configuration in documentation or test fixtures. Document field names and bounded collection rules when needed to explain the approved metadata allowlist, but never include live attribute contents.

## User workflow
- The user primarily works from an iPhone and does not use Terminal. Prefer GitHub-hosted changes, Marketplace/HACS workflows, and one small actionable user step at a time.
- Explain when the user needs to install, restart, inspect, approve, or report a result.
- Preserve the user's preference for explicit approval before merging or publishing.
- End every project response with a complete, copy-ready memory-refresh handoff prompt and a suggested chat title. Do not imply the assistant can rename the chat.
