---
name: Per-entry retry loops made one retry wait three times its delay
kind: finding
attached_to:
  - {to: working-time-limit-needs-clock-limit, as: evidence+}
---
Async fs.rm gives every child entry its own retry loop with linear backoff, so maxRetries 1 with retryDelay 5000 took about 15 s, not 5 s. A retry count times its delay is not a time bound.

## Sources
- notes/items/nodejs-org-api-fs-html-fsrmpath-options-callback.md: observed in Node issue 64016 as the note reports it; the per-entry structure read in lib/internal/fs/rimraf.js; bears on the deadline technique no-unbounded-waits-unattended, since a retry budget does not bound the wait

## History
- 2026-11-17 b78: created from the Node fs.rm docs study
- 2026-11-17 f-b78: moved from retry-only-on-the-cause to limits-outside-the-agent, the idea above no-unbounded-waits-unattended (verifier b78, log 11928): a retry budget is not a time bound, so a deadline is needed
- 2026-11-17 f-fix-b79: moved from limits-outside-the-agent to the new idea retry-budget-not-a-time-bound (verifier fix-b79, log 12622): the store_gap named a missing idea, and limits-outside-the-agent is about an agent's self-scheduling budget
