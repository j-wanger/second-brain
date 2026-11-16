---
name: Most divergent patches could not be called right or wrong
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
Of 77 passing patches flagged as diverging from the reference, manual review found 28.6% incorrect, 5.2% correct and 66.2% uncertain, mostly because the issue text left the behaviour unspecified.

## Sources
- notes/items/arxiv-org-abs-2503-15223.md: PatchDiff study; one main labeller; the authors extrapolate about 11% of plausible patches incorrect, about 6.4 points of inflation, with a stated interval of 9.39%

## History
- 2026-11-16 b25: created from the PatchDiff study
