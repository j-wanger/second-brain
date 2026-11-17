---
name: Restart fresh with the stopped run's diff as an opt-in overlay
kind: technique
attached_to:
  - {to: spend-before-the-run, as: technique}
---
Save the stopped run's git diff; start a fresh same-model run on a clean tree with an overlay tool (diff, status, on, off) that starts off, and a note that the edits may be wrong: reproduce the issue first.

## Sources
- notes/items/arxiv-org-abs-2608-03222.md: Fail-Fast, Restart-Smart, Section 3.2 and Appendix C

## History
- 2026-11-16 b51: created from Fail-Fast, Restart-Smart
