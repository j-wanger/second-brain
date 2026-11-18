---
name: A goal-aware judge cut test logs without losing required lines
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
A small judge dropping test-log blocks only at P(not needed) of 0.9 or more cut 40.2%, losing 0 of 72 required lines (held out: 46.4%, 0 of 19); keeping failures only lost 9 and 6.

## Sources
- sources/repos/qybaihe__mu.md: README.md; synthetic projects plus 13 hand-written edge cases, goals and labels written by the authors, one judge version; measures what reaches the model, not task completion

## History
- 2026-11-18 b151: created from the mu repo study
