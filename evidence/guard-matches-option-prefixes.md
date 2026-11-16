---
name: Match long options by unique prefix in a command guard
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
A command guard matches long options by unique prefix, as the tool itself does, so an abbreviation such as --har counts as --hard and cannot slip past a rule.

## Sources
- notes/items/gh-kenryu42-cc-safety-net.md: git rules in src/core/rules/destructive.ts (26 git rule ids); read in code, not run

## History
- 2026-11-16 b37: created from CC Safety Net
