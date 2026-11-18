---
name: Drop a retried progress batch by publisher and sequence number
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
A long-running agent workflow publishes progress to a durable, offset-addressed log that outside observers long-poll by offset; each batch carries a publisher id and sequence, and a batch at or below the last seen sequence is dropped whole.

## Sources
- sources/repos/temporalio__sdk-python.md: temporalio/contrib/workflow_streams/_stream.py and README.md (unmeasured)

## History
- 2026-11-18 b158: created from the Temporal Python SDK repo study
- 2026-11-18 f-b158: verifier b158 (log 21033): technique moved from bound-durable-records to retry-only-on-the-cause, beside idempotency-key-replays-or-conflicts; dropping a retried batch by sequence is an idempotent-retry technique, not a bound on records; statement unchanged
