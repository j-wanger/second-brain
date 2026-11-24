---
name: "Removing a deterministic tool-call diff kept judge recall but turned two blocks into warnings"
kind: finding
attached_to:
  - {to: side-effect-call-diff-hard-fail, as: mixed}
---
Turning off a deterministic tool-call diff ahead of model judges left warn-or-block recall on 25 regression edits at 0.80 (20/25) and cut cost per verdict from $0.0384 to $0.0339, but two edits it had hard-failed fell from block to warning.

## Sources
- sources/repos/lloydjf__ratchet.md: 25 regression edits (5 tool-argument, 2 side-effect); recall counts block or warn; per-edit decisions in the repo's bench results file: with the diff off, two edits it had hard-failed (one tool-argument) were only warned, and judge noise moved two other edits, one each way

## History
- 2026-11-23 b177: created from Ratchet note item 16 (measurement lens)
- 2026-11-23 f-b177: evidence- changed to mixed, name and statement restated (verifier b177, log 23106): recall counting warnings could not show the hard fail's effect; the repo's per-edit results show two blocks it decided became warnings with it off; dangling "In the same pilot" removed
