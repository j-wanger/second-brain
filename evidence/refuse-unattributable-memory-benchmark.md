---
name: A memory benchmark refuses runs it cannot attribute
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
  - {to: record-harness-version, as: technique}
---
Refuse a memory benchmark run on a corpus with no distractors, where recall is trivially 1.0, and refuse to attribute a delta between runs that differ in corpus, ingest config, retrieval config or search backend.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: memory-benchmarks.md; the oracle variant held only evidence sessions in 500/500 instances (unmeasured as a check)

## History
- 2026-11-18 b135: created from the KiroCrew repo study
