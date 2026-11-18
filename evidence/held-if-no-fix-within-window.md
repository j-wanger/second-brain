---
name: Count a merge as held only if no fix touches it within a window
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Count a merged change as held only if no later fix touches its files within a fixed window, such as 7 days, and report the held share beside throughput.

## Sources
- notes/items/arxiv-org-abs-2610-36254.md: the note's application of the paper's audit-window rule (inferred, untested)
- notes/items/gh-winnin-farol.md: labelCommits marks a commit bad when a later revert names it or a fix-subject commit within 14 days touches its files, then reports bad rates per verdict

## History
- 2026-11-16 b65: created from the Instant Software Factories case study
- 2026-11-17 b85: Sources line from farol
