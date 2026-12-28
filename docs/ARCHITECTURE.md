# Architecture and privacy boundaries

## Data flow
Home Assistant in-process APIs and the default Core log file → bounded in-memory collection → redaction → sanitized analysis → local JSON/TXT/ZIP output.

## Collection boundaries
The collector reads Home Assistant entity states for aggregate counts and availability/classification views, config-entry domains and setup states, the Home Assistant version, and a bounded tail of `home-assistant.log` when readable. It also uses the entity registry to associate entities with provider integration domains and to resolve update-entity metadata. Entity attributes are not collected wholesale: the update-entity inventory reads only a bounded allowlist of fields (`title`, installed/latest versions, update progress, release summary, and release URL) from `update` entities, with text-length limits and a 100-entity cap. Config-entry IDs and entity IDs are used only for in-memory matching and are not included in the returned inventory. The collector does not read config-entry data/options, secrets files, unrestricted YAML, recorder databases, or original log exports.

Supervisor/OS logs, host metrics, recorder internals, and automation traces are deferred until supported access paths and permissions can be validated.

## Redaction
The initial pattern-based redactor masks common credential assignments, bearer tokens, email addresses, MAC addresses, IPv4 addresses, URL credentials, entity IDs, home-directory usernames, and long token-like strings. Pattern matching cannot guarantee detection of every identifier or secret. Human review is required before sharing.

## Remediation safety
Diagnostics and recommendations are read-only with respect to Home Assistant's configuration, entities, integrations, and devices. The integration does write its own local diagnostic reports, persisted observations/history, user-managed classification and investigation metadata, and focused prompt files after explicit user action. It does not modify Home Assistant configuration, restart integrations, delete entities, or control devices. Future remediation proposals must include evidence, impact, risk, a rollback plan, and an explicit user approval step before any execution capability is considered.

## Scheduling
A persisted schedule checks for weekly and monthly reports hourly. First-run schedules are set one week and one month after setup rather than creating a large report immediately during installation.


## Persistent diagnostic history

The integration stores issue lifecycle records and up to 90 aggregate report-time trend samples using Home Assistant's local Store helper. Issue occurrence counts increase only when an issue previously marked resolved becomes active again; repeated observations during the same active period update last-seen metadata without incrementing recurrence. Recurrence summaries expose rule identifiers, short titles, severity, status, occurrence counts, and timestamps. Active recurring issues produce an additional advisory recommendation. This is recurrence of a diagnostic rule, not proof of an identical root cause. Trend samples store aggregate counts and statuses only. Neither history stores entity IDs, config-entry IDs, raw log text, or configuration contents. Availability-observation storage retains up to 1,000 events locally, including availability transitions, missing/returned entities, source changes, and user investigation start/status updates. The dedicated history sensor and the Health Overview's paginated detail-page sensors expose only the 100 most recent events in their respective event arrays, while the history sensor's state reports the total retained-event count; therefore the count may exceed the number of rows exposed to the card.

## Persisted-state recovery

The coordinator validates the shape of its local schedule store during setup before registering its periodic callback. If the top-level stored value is not a dictionary, it starts from safe defaults. Invalid history containers and malformed history records are discarded individually, while valid records and unknown forward-compatible keys are preserved. Invalid cached repair-plan/compatibility objects and invalid report counters are reset to safe defaults. This is a recovery boundary for malformed local state, not a backup or migration mechanism; users should still keep normal Home Assistant backups. Availability-event normalization scans newest-to-oldest, skips malformed records, retains up to the 1,000 newest valid events, and restores chronological append order. Invalid tail entries therefore cannot displace valid events from the retained window.


## Report publication recovery

Report JSON, text, prompt, and ZIP artifacts are assembled in a temporary directory before publication. A hidden pending marker is created before the staged files are moved into the reports directory. The coordinator records the published ZIP path in the local Store and only then finalizes the marker. On startup, pending transactions are reconciled against that persisted path: a transaction referenced by the Store is finalized, while an unreferenced transaction and its partial artifacts are removed. Abandoned staging directories are also removed. Existing reports without transaction markers are left untouched. This closes the restart window between report publication and Store persistence; it does not replace normal backups.

Focused repair prompts use the same recoverable publication pattern: a pending marker is created before the prompt file is written, the investigation record (including the prompt path) is saved to the local Store, and the marker is removed only after that save succeeds. On startup, a pending prompt whose path is present in persisted investigation history is preserved; an uncommitted prompt is removed. This prevents abandoned focused-prompt files after a crash or failed Store write.

Scheduled report generation now advances its weekly or monthly due date in the same candidate schedule and Store write that commits the report metadata. A restart after a successful report commit therefore does not cause the same overdue scheduled review to be generated again simply because a separate due-date save was interrupted.

Cancellation handling: report and focused-prompt writers run in worker threads, which cannot be stopped by cancelling the awaiting coroutine. The async wrappers therefore shield the worker, wait for it to finish after cancellation, and remove the uncommitted artifacts and pending marker before propagating cancellation. If cancellation occurs later during the Store save, the pending marker remains as a recovery signal for the next startup.


## Entity classification disappearance grace period

A classified entity that is absent is retained with its first missing timestamp. The default 20-minute configurable grace period avoids treating brief Home Assistant restart/reload gaps as actionable review events. If the entity returns within the grace period, the recovery timestamp and duration are retained without raising a review flag. If it remains absent beyond the grace period, or returns at or after that period, the classification is flagged for user review. Recovery status, timestamp, and duration are scoped to the latest disappearance episode and are cleared when a new episode starts. A return at or after the threshold is labeled after-grace; an invalid duration is explicitly labeled unknown. Legacy transient flags are reconciled only when their review timestamp matches the same short-return event, so a later brief restart cannot erase a review earned by an earlier prolonged outage. Source identity and availability-change triggers remain independent and are never cleared by transient-disappearance reconciliation. Existing classifications and their user-authored reasons are never changed by this logic.


## Sensor summary and detail contracts

The `Health Status` and `Health Overview` sensors expose a deliberately compact summary attribute set. They do not duplicate every detailed collection. Unavailable investigation groups are exposed by the `Unavailable Details` sensor as `unavailable_investigation_groups`. Integration attention-domain records are exposed by the `Integration Details` sensor under `integration_inventory.attention_domains`. Dashboard templates and other consumers must read those collections from their owning detail sensors rather than assuming they are attributes of Health Status or Health Overview. The Health Overview `detail_entities` attribute identifies the supported detail entities, including the report-verification entity.

Entity IDs in examples are defaults, not proof of the IDs assigned in an existing installation. Home Assistant may preserve registry IDs from earlier versions; use the live entity registry when adapting dashboards or card configuration, and do not rename an existing entity solely to match documentation.


The Recorder-size guard can replace an oversized detail sensor's normal attributes with an explicit overflow marker and preservation metadata. Consumers must distinguish that marker from an empty collection: an overflowed detail sensor does not mean that no groups or attention records exist. The optional dashboard checks the overflow marker and directs the user to report verification rather than displaying a false empty state. Dynamic detail-page sensors expose paginated records for consumers that implement page aggregation.


## Persistent-notification restart recovery

Home Assistant persistent notifications are held in an in-memory collection and are not restored from the Health Manager's local Store after a restart. The coordinator therefore marks both notification paths for one startup reconciliation. When a due classification-review or unavailable-investigation notification exists, it is recreated even if its persisted fingerprint matches the previous delivery. Notification creation occurs before the delivery fingerprint and timestamp are saved. If notification creation or Store persistence fails, reconciliation remains pending and the next refresh retries using the same stable notification ID, updating rather than duplicating the notification. Disabled or no-longer-due notifications are dismissed and their delivery metadata is cleared. This provides retryable at-least-once delivery; it does not guarantee delivery if Home Assistant itself remains unavailable.

Coordinator regression coverage: `tests/test_notification_reconciliation.py` executes the production notification methods against controlled Home Assistant notification and Store fakes. It verifies first-refresh recreation despite matching persisted fingerprints, subsequent deduplication, retry after notification creation or Store-save failure, stable notification IDs across retries, independence of the two notification paths, and dismissal when notifications are disabled. These tests validate coordinator control flow and persistence ordering; they do not replace a real Home Assistant restart test.
