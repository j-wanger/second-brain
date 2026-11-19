---
name: A working-time limit needs a clock-time limit beside it
aliases: [working limit, time spent waiting excluded, retries times delay, nested retry wait, A retry budget is not a time bound]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
---
A limit on working time, which excludes time spent retrying or waiting on shared resources, does not bound clock time. Set a clock-time limit beside it.

## Implementations
- sources/repos/UKGovernmentBEIS__inspect_ai.md: Inspect's working-time limit excludes rate-limit retries and waits on shared resources, so its docs say always to set a clock-time limit beside it (unmeasured)
- notes/items/nodejs-org-api-fs-html-fsrmpath-options-callback.md: Node's async fs.rm gives every child entry its own retry loop with linear backoff, so the wait exceeds maxRetries times retryDelay

## History
- 2026-11-17 f-b107: created (verifier b107, log 15353): the Inspect line on retry-budget-not-a-time-bound was a related idea, not the same one; moved here as a partial with an overlaps relation
- 2026-11-18 c: merged in retry-budget-not-a-time-bound (Same rule as working-time-limit-needs-clock-limit ('does not bound clock time. Set a clock-time limit beside it'), with a narrower example: 'a retry count times its delay does not bound how long a retried operation waits'.)
