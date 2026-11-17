---
name: Mutants on one line were almost always all killed or all alive
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
On lines with several mutants, over 90% of lines had every mutant killed or every mutant survive, so one mutant per line loses little signal.

## Sources
- notes/items/arxiv-org-abs-2103-07189.md: Sec. IV-D

## History
- 2026-11-17 b78: created from Google's mutation testing in code review study
