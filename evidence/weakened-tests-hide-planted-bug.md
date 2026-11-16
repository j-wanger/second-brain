---
name: Hide a planted bug by weakening tests, and use the reverse as the spec
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
The bug generator emits a test script, oracle test list, output parser, bug diff, and a diff weakening the tests to hide the bug. The solver's whole spec is the reverse of the weakening diff, with no issue text.

## Sources
- notes/items/arxiv-org-abs-2512-18552.md: Self-Play SWE-RL, Sec. 2.3; one model injects and solves from a bare repo image
- notes/items/arxiv-org-abs-2512-18552.md: synthetic natural-language issues failed as specs (App. E)
- notes/items/arxiv-org-abs-2512-18552.md: training on such tasks gave +10.4 points on SWE-bench Verified and +7.8 on SWE-Bench Pro; one base model, no public code, no hidden test split

## History
- 2026-11-16 b26: created from Self-Play SWE-RL
