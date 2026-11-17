---
name: The stop-or-continue decision lives in a tested transition table
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Move a review loop's stop-or-continue decision from prose into a tested transition table that rejects same-family reviewer pairs and returns review unavailable on an unknown verdict, an out-of-range score or missing evidence.

## Sources
- notes/items/gh-wanshuiyin-auto-claude-code-research-in-sleep.md: tools/review_gate.py, 559 lines; model families derived by regex; unmeasured

## History
- 2026-11-16 b47: created from the ARIS auto-research study
