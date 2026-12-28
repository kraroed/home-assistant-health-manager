# Project roadmap

This is a quality- and evidence-driven roadmap, not a deadline commitment. Priorities may change after live testing or user feedback. Keep completed work in the checklist/status record and do not treat planned items as implemented.

## Phase 1 — Reliable diagnostics foundation
**Goal:** trustworthy local diagnostics, safe persistence, and verifiable reports.

Existing baseline includes local-only bounded collection, redaction, issue lifecycle/trends, weekly/monthly reports, report verification, recovery-safe publication, and focused AI repair prompts.

Ongoing maintenance:
- Reconcile release documentation and current beta tags.
- Keep CI and test evidence current on exact commits.
- Continue safe Home Assistant OS installation/regression checks.
- Maintain Recorder-size handling and verified archive behavior.

## Phase 2 — Availability lifecycle and investigation quality
**Goal:** help users understand unavailable/missing/unknown transitions without false recovery or unsupported causal claims.

Existing baseline includes availability observation/history, grouping, missing-entity handling, grace periods, and user-managed investigations.

Continue to validate:
- Distinguish unavailable, unknown, missing, and returned events.
- Never treat unknown as confirmed recovery.
- Preserve event timestamps, affected entity IDs, and user notes.
- Keep investigation status user-managed.
- Test restart/reload transient behavior and prolonged missing behavior safely.

## Phase 3 — Phone-first card usability
**Goal:** make core health workflows understandable and practical on a phone.

Existing baseline: seven views, classification workflows, integration/investigation views, availability History event list, focused Repair History records, and scroll optimizations.

Current active improvement:
- PR #22 makes retained availability-history entries expandable.
- CI for the PR head passed; review and explicit user merge approval remain.
- After merge/release, user validation must confirm tap-to-expand behavior on the installed card.

Further usability opportunities (not commitments until prioritized):
- Improve event readability and concise action descriptions.
- Make long entity ID lists readable/copyable without horizontal overflow.
- Ensure empty, unavailable, and malformed event states are clear.
- Maintain accessible touch targets and predictable one-item expansion.

## Phase 4 — Compatibility, trends, and actionable context
**Goal:** explain what changed and what needs attention while preserving uncertainty.

Potential follow-up:
- Continue validating update-entity provider/domain detection.
- Improve compatibility evidence without presenting it as a guarantee.
- Refine integration attention and trend summaries using bounded, redacted data.
- Avoid duplicate alerts and repeated review prompts when nothing changed.

## Phase 5 — Controlled maintenance assistance
**Goal:** help the user prepare safe repairs without taking control away from them.

Existing AI prompt generation is local and user-initiated; it asks for research, risk, rollback, and validation and forbids unapproved changes.

Any move toward executing repairs is out of scope until separately designed and explicitly approved. Required controls would include per-action consent, narrow allowlists, preconditions, evidence, rollback, audit history, and safe failure handling.

## Cross-cutting release gates
- Privacy and local-only boundaries preserved.
- Automated tests and CI pass on exact commit.
- Cross-repository contracts remain compatible.
- Live HA OS/card validation recorded where required.
- Documentation/checklists updated in the same work cycle.
- User explicitly approves merge and separately approves release.
