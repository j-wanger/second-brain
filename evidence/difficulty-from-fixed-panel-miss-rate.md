---
name: Rate each planted item's difficulty by a fixed panel's results
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Measure an item's difficulty, not label it: the solve rate of a fixed strong agent, or the share of a fixed panel of baseline test suites that miss a planted bug. Items every panel member catches add no signal.

## Sources
- notes/items/arxiv-org-abs-2510-19898.md: BugPilot Section 5.1 defines difficulty as a strong agent's solve rate; the panel-of-suites form is the note's adaptation
- notes/items/arxiv-org-abs-2605-15229.md: retire planted bugs every variant catches, since they give no discordant cells (inferred)

## History
- 2026-11-16 b26: created from BugPilot
- 2026-11-16 b26: Sources line from PBT-Bench; statement unchanged
