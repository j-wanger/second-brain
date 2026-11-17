---
name: Measure review usefulness by whether flagged lines change soon
aliases: [Outdated Rate]
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Score a reviewer's comments by the share where any line in the flagged range changed in a later commit within one week, computed from version control alone as a label-free acted-on signal.

## Sources
- notes/items/arxiv-org-abs-2501-15134.md: BitsAI-CR Sec 3.4; counts any edit to the range, including unrelated refactors; no control group
- notes/items/arxiv-org-abs-2601-01129.md: code resolution rate: a comment counts as resolved when its lines change in the next commit; any edit counts, so report it as touched, not fixed
- notes/items/arxiv-org-abs-2510-05450.md: Atlassian counted a comment resolved when a later commit modified the exact line it sat on; this counts incidental edits and misses fixes made elsewhere

## History
- 2026-11-16 b32: created from BitsAI-CR
- 2026-11-16 b32: Sources line added, from RovoDev Code Reviewer
- 2026-11-17 b82: Sources line from the Atlassian review comment type study
