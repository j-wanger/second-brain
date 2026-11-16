---
name: Count the verdict flips needed to reverse a decision
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
For each decision drawn from verdicts, such as a best-candidate pick or a ranking, count the minimum number of verdict flips that would reverse it, and compare that margin with the measured flip noise.

## Sources
- notes/items/arxiv-org-abs-2610-14460.md: Sec. 5.2, App. E: margins of 13 (best node) and 7 (ranking) explained why decisions held

## History
- 2026-11-16 b18: created from Re-executing Coding-Agent Evaluations
