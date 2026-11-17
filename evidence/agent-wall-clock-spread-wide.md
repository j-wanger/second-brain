---
name: A coding agent's wall-clock time varied more than its median
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
On small PR tasks, a coding agent's wall-clock time had a standard deviation of about 180 s against a median of 99 s, so compare paired cells with a count-based test, not means.

## Sources
- notes/items/arxiv-org-abs-2601-20404.md: the note's reading of the released data; it recommends paired cells and a count-based test

## History
- 2026-11-16 b67: created from the AGENTS.md efficiency paper
- 2026-11-17 f-b67: conclusion replaced with the note's advice (verifier b67, log 10466): the same source separated the arms with one run per task per condition by a sign test
