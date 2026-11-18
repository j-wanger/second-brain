---
name: A retry budget is not a time bound
aliases: [retries times delay, nested retry wait]
kind: principle
parent: null
hubs:
  - {hub: unattributed-results, role: primary}
relations:
  - {to: working-time-limit-needs-clock-limit, type: overlaps, why: "shared: a budget that is not counted in clock time does not bound clock time; this one is about a retry count times its delay"}
merged_into: working-time-limit-needs-clock-limit
---
A retry count times its delay does not bound how long a retried operation waits: retries nested per entry and growing backoff make the worst case larger. Do not treat retries as a time bound.

## Implementations
- notes/items/nodejs-org-api-fs-html-fsrmpath-options-callback.md: Node's async fs.rm gives every child entry its own retry loop with linear backoff, so the wait exceeds maxRetries times retryDelay

## History
- 2026-11-17 f-fix-b79: created (verifier fix-b79, log 12622): the f-b78 store_gap said no idea states that a retry budget is not a time bound, so the outcome is new; nested-retries-tripled-the-wait moved here
- 2026-11-17 b107: Implementations line from the Inspect repo; statement unchanged
- 2026-11-17 f-b107: Inspect working-limit line moved to the new partial idea working-time-limit-needs-clock-limit (verifier b107, log 15353): a working-time budget has no retry count, so it is a related idea, not this one; overlaps relation added; statement unchanged
- 2026-11-18 c: merged into working-time-limit-needs-clock-limit: Same rule as working-time-limit-needs-clock-limit ('does not bound clock time. Set a clock-time limit beside it'), with a narrower example: 'a retry count times its delay does not bound how long a retried operation waits'.
