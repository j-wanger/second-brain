---
name: Pin the metric tool's version across compared runs
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Pin the version of the tool that computes a score when comparing runs, because rule changes in the tool make its scores incomparable across versions.

## Sources
- notes/items/earendil-com-posts-measuring-code-sloppiness.md: the bench pins its checker version because rule changes made verbosity incomparable across runs
- notes/items/gh-nicobailon-pi-subagents.md: a grading harness built on a dependency pushed daily would confound the effect under test with version drift (unmeasured)

## History
- 2026-11-16 b11: created from Measuring Code Sloppiness
- 2026-11-16 b14: Sources line from pi-subagents; statement unchanged
