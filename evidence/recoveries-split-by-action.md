---
name: Different failed problems were recoverable by different actions
kind: finding
attached_to:
  - {to: match-compute-to-difficulty, as: evidence+}
---
Successful recoveries split into 28% solvable only by a cheap retry, 45% only by escalation and 27% by either; about 30% of attempted problems were solved by no action.

## Sources
- notes/items/arxiv-org-abs-2607-19338.md: CodeRescue, exhaustive run; withdrawn at the company's request; code departs from the paper (escalate context, calibration margin); n=360, single-shot function-level code

## History
- 2026-11-16 b51: created from CodeRescue
