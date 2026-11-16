---
name: Measure a patch as net added syntax units
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
Parse each touched file before and after the patch (docstrings removed), align the syntax units with an exact Myers diff, and report added minus deleted units; formatting, comments and name length cost nothing, and each block adds one unit.

## Sources
- notes/items/parsimony-lasu-dev.md: Parsimony's analyzer; past 500 edits it falls back to an approximation and flags the file; it counts size, not reuse

## History
- 2026-11-16 b15: created from Parsimony
