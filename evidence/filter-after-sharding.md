---
name: Filter selected tests after the shard is chosen
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
With sharded test jobs, apply test selection after each job picks its shard, since separate jobs may get different skip answers and filtering first would make the shards disagree.

## Sources
- notes/items/docs-datadoghq-com-tests-test-impact-analysis-setup-javascript.md: a code comment in the Jest integration; unmeasured

## History
- 2026-11-16 b35: created from the Datadog Test Impact Analysis docs
