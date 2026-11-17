---
name: Cache paid model calls by a hash of model and input
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Cache each paid model call in a database keyed by a hash of the model id, any retry feedback and the input text, so re-runs and eval re-runs are served from the cache and never call the model again.

## Sources
- sources/repos/AlexITC__expense-tracker.md: StatementExtractionService.scala and StatementPipelineEval.scala; sha256 key; unmeasured

## History
- 2026-11-17 b87: created from the expense-tracker repo note
