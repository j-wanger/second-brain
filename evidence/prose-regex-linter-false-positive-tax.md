---
name: A regex linter over prose kept paying for false positives
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
A regex linter over agent instruction prose logged 16 false-positive fixes in its changelog across 65 releases in 7 months, a steady cost of matching prose by pattern.

## Sources
- notes/items/gh-yawlabs-ctxlint.md: one tool's changelog, counted by the note author

## History
- 2026-11-16 b39: created from ctxlint
