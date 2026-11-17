---
name: Reuse a cached answer for a near-identical generated question
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Embed each new self-generated question; when the nearest cached question lies under distance 0.05, reuse its answer instead of calling the model.

## Sources
- sources/repos/MineDojo__Voyager.md: agents/curriculum.py qa_cache (unmeasured; no check that the near match asks the same thing)

## History
- 2026-11-17 b99: created from the Voyager repo study
