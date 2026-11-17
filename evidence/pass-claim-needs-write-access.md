---
name: A pass claimed in a comment counts only from an author with write access
kind: technique
attached_to:
  - {to: records-out-of-the-agents-reach, as: technique}
---
Count a comment stating a check passed only when a permission lookup shows its author has admin or write access; bot and app comments never count, and a lookup that errors counts as no.

## Sources
- sources/repos/CapeOfGoodCode__prepush-ci.md: land_comments.py and its design note

## History
- 2026-11-17 b90: created from the prepush-ci repo
