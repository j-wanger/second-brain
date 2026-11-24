---
name: "Removing a deterministic tool-call diff left judge recall unchanged"
kind: finding
attached_to:
  - {to: side-effect-call-diff-hard-fail, as: evidence-}
---
In the same pilot, turning off a deterministic tool-call diff ahead of the model judges left regression recall at 0.80 (20/25), including tool-argument and side-effect edits, while cost per verdict fell from $0.0384 to $0.0339.

## Sources
- sources/repos/lloydjf__ratchet.md: 25 regression edits (5 tool-argument, 2 side-effect); recall counts block or warn, so a hard fail turning a warn into a block does not show

## History
- 2026-11-23 b177: created from Ratchet note item 16 (measurement lens)
