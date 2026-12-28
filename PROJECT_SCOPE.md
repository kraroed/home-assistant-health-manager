# Project scope

## Mission
Provide a local-first Home Assistant health and diagnostics manager with a phone-friendly companion Lovelace card. Help the user understand platform health, availability patterns, integrations, diagnostic history, and safe next steps without requiring cloud processing or automatic remediation.

## Repositories
- Integration: https://github.com/kraroed/home-assistant-health-manager
- Lovelace card: https://github.com/kraroed/lovelace-home-assistant-health-manager-card

The integration owns collection, analysis, persistence, report generation, event/history data, services, and entity contracts. The card presents that data and provides explicit user-driven workflows. Keep the responsibilities separate and document cross-repository compatibility.

## Non-negotiable commitments
- Local-only diagnostics; no telemetry, cloud processing, remote uploads, or outbound network requests.
- Read-only diagnostic collection and recommendations.
- No automatic repairs, configuration changes, restarts, entity deletion, device control, or automatic dismissal/reclassification.
- Explicit user approval for any future repair execution; each proposed action must explain evidence, impact, risk, and rollback.
- Sanitized reports are stored locally under `/config/health_manager/reports`; redaction is best-effort and human review is required before sharing.
- Preserve user-authored entity classifications, reasons, and investigation tracking.
- Be conservative about causality: an availability association or integration attribution is evidence, not proof of root cause.
- Prefer mobile-friendly, clear, accessible interfaces and simple Marketplace/HACS installation.

## Integration scope
- Scheduled weekly and monthly diagnostics and local report generation.
- Health overview, entity availability/unknown counts, integration inventory, platform update inventory, compatibility assessment, trends, recurring issue lifecycle, and collection coverage.
- Entity classifications and review intervals, including missing-entity grace handling.
- Availability observations, retained history events, grouping, and user-managed investigations.
- Report and focused-prompt verification, including recovery-safe publication.
- Copy-ready AI repair/validation prompts generated locally, with no automatic sending and no execution without user approval.

## Card scope
- Seven current views: Overview, Unavailable, Unknown, Integrations, Investigations, History, and Repair History. History is the availability-event timeline; Repair History is the focused repair-prompt investigation record view.
- Display consolidated health information and report-verification state.
- User-selected classification and review workflows; no automatic classification.
- Investigation tracking and retained availability history.
- Phone-first interaction, reliable scrolling, and readable expandable detail where useful.

## Out of scope unless separately approved
- Cloud analytics, telemetry, hosted report storage, automatic remediation, automatic device control, or automatic changes to user classifications.
- Treating an unknown or unavailable state as a confirmed fault without evidence.
- Requiring external paid tools, a terminal, or manual YAML editing for normal user workflows.
- Claiming full compatibility from CI alone; live Home Assistant OS testing remains a distinct gate.

## Definition of done
A feature is not complete until its scope and behavior are documented, automated tests cover relevant cases, required CI passes on the exact commit, compatibility is considered across both repositories, and any required live Home Assistant test is recorded. Release and merge require the user's explicit approval.
