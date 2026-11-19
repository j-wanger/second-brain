---
name: 70% of high-priority bugs had a coupled mutant; the rest mostly had no operator
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: mixed}
---
Of 1,502 high-priority bug fixes, 1,043 (70%) had a mutant live before the fix and killed only by its triggering tests. Of 50 sampled uncoupled bugs, 23 had no possible operator (config, spec, protocol), 13 a missing one.

## Sources
- notes/items/arxiv-org-abs-2103-07189.md: all mutants per line, so the shipped one-per-line system would flag fewer; statement block removal produced most coupled mutants; 14 of the 50 hit weak operators

## History
- 2026-11-17 b78: created from Google's mutation testing in code review study
- 2026-11-18 x: attached both for and against measure-checker-on-a-panel; now one mixed attachment (owner ruling: mixed type)
