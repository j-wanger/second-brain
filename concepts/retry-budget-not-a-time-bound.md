---
name: A retry budget is not a time bound
aliases: [retries times delay, nested retry wait]
kind: principle
parent: null
hubs:
  - {hub: unattributed-results, role: primary}
relations: []
---
A retry count times its delay does not bound how long a retried operation waits: retries nested per entry and growing backoff make the worst case larger. Do not treat retries as a time bound.

## Implementations
- notes/items/nodejs-org-api-fs-html-fsrmpath-options-callback.md: Node's async fs.rm gives every child entry its own retry loop with linear backoff, so the wait exceeds maxRetries times retryDelay

## History
- 2026-11-17 f-fix-b79: created (verifier fix-b79, log 12622): the f-b78 store_gap said no idea states that a retry budget is not a time bound, so the outcome is new; nested-retries-tripled-the-wait moved here
