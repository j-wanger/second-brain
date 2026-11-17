---
name: Count assertions per matched test across a change
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Count assertions per test before and after a change, matching tests by name or near-identical body; flag tests whose assertions dropped or that vanished, and make a deletion an error when the change edited the code it exercised.

## Sources
- notes/items/gh-tranhuuhuy297-narc.md: narc internal/testblocks and internal/rules/accounting

## History
- 2026-11-17 b75: created from narc
