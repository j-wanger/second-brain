---
name: Unrelated-behaviour regressions led the wrong passing patches
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Divergent passing patches implemented the same intent differently (46.8%), added an unrequested change (27.3%), did not align (20.8%) or missed a change (5.2%); regressions in unrelated behaviour were 11 of 22 incorrect ones.

## Sources
- notes/items/arxiv-org-abs-2503-15223.md: PatchDiff study manual review of 77 flagged patches

## History
- 2026-11-16 b25: created from the PatchDiff study
