---
merged_into: self-play-difficulty-filter
name: Keep the mutants that evade several model-written suites
kind: technique
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: technique}
---
Generate ten model-written suites per instance and keep mutants that evade more than three of them, top half by survival, so the remaining items separate strong test writers from weak ones.

## Sources
- notes/items/arxiv-org-abs-2605-22175.md: SWE-Mutation framework/self_play.py; it counts an exception as an evasion, which fails open

## History
- 2026-11-16 b26: created from SWE-Mutation
- 2026-11-16 m-b23: merged into self-play-difficulty-filter (same SWE-Mutation self-play filter, already created by b25 from the ACL note of the same paper)
