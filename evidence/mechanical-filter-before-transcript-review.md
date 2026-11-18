---
name: Narrow transcripts by mechanical signal before a model reviews them
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Find pathologies with a mechanical signal first, such as normalized repeats of failing code or git commands that read the answer; send a model only the matching turns, and skip full review for logs so matched.

## Sources
- sources/repos/hyang0129__onlycodes.md: swebench/analyze/semi_mechanical.py (unmeasured)

## History
- 2026-11-17 b131: created from the onlycodes repo study
