---
name: Rule checks passed every compliant patch and caught most planted violations
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Calibrating rule checks before use: on 455 development patches all 1,010 compliant checks passed, 302 of 341 planted violations were caught, and all 39 misses were misleading docs from one proxy check.

## Sources
- notes/items/arxiv-org-abs-2610-07757.md: RepoNormBench; the docs check only sees whether docs changed; the note proposes the same protocol (known-good must pass, planted must fail, name each miss's class)
- sources/repos/SYSUSELab__RepoNorm.md: docs/reproduction.md: 455 patches, 1,351 checks; 1,010 compliant passed, 302 violating failed, 39 violating passed

## History
- 2026-11-16 b33: created from RepoNorm
- 2026-11-17 b104: Sources line from the RepoNorm repo study
