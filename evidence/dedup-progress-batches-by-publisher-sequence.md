---
name: Drop a retried progress batch by publisher and sequence number
kind: technique
attached_to:
  - {to: bound-durable-records, as: technique}
---
A long-running agent workflow publishes progress to a durable, offset-addressed log that outside observers long-poll by offset; each batch carries a publisher id and sequence, and a batch at or below the last seen sequence is dropped whole.

## Sources
- sources/repos/temporalio__sdk-python.md: temporalio/contrib/workflow_streams/_stream.py and README.md (unmeasured)

## History
- 2026-11-18 b158: created from the Temporal Python SDK repo study
