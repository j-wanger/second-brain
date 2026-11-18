---
name: Grade a team by the patch it integrated
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Grade a team's patches as identical, else a plain git merge, else the lead's patch alone, which must pass both features; drop union merge and member fallback, which reward lucky non-overlap rather than integration.

## Sources
- sources/repos/cooperbench__CooperBench.md: eval/sandbox.py and CHANGELOG.md; unmeasured

## History
- 2026-11-17 b120: created from the CooperBench repo study
