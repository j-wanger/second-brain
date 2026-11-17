---
name: Cache paid model calls by a hash of model and input
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Cache each paid model call in a database keyed by a hash of the model id, any retry feedback and the input text, so re-runs and eval re-runs are served from the cache and never call the model again.

## Sources
- sources/repos/AlexITC__expense-tracker.md: StatementExtractionService.scala and StatementPipelineEval.scala; sha256 key; unmeasured

## History
- 2026-11-17 b87: created from the expense-tracker repo note
- 2026-11-17 f-b87: verifier b87 (log 13140): moved from cost-beside-accuracy (caching reports no cost beside accuracy) to bind-check-to-hash, beside content-hash-eval-cache: a call's result is tied to the hash of its input
