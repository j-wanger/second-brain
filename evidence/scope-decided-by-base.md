---
name: Decide what is measured from the base, not from the change
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Decide each file's status, such as generated or out of scope, from the base commit only, so a change cannot remove itself from measurement by adding a marker such as a generated-file header.

## Sources
- notes/items/parsimony-lasu-dev.md: Parsimony's generated-file rule

## History
- 2026-11-16 b15: created from Parsimony
