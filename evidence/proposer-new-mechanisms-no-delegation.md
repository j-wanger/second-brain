---
name: An agent proposer builds new mechanisms and does not delegate
kind: technique
attached_to:
  - {to: regularize-search-moves, as: technique}
---
Tell an agent proposer to build new mechanisms rather than parameter-only variants, which almost always regress or tie, to work in its main session since constraints get lost when delegated, and to report on each past iteration.

## Sources
- sources/repos/gepa-ai__gepa.md: src/gepa/oa/engines/meta_harness.py; reports of at most 30 lines; per-example frontier winners read to design combinations; unmeasured

## History
- 2026-11-17 b127: created from the GEPA repo study
