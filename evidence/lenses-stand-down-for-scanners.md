---
name: Small triggered review prompts that stand down where a scanner covered the file
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Split review guidance into small prompts, each with triggers (file globs, replaced lines), suppression rules, a worked example and a confidence floor; select them per diff, and stand one down where a scanner rule already covered that file.

## Sources
- notes/items/gh-openqodex-openqodex.md: 49 lens files in one pre-push reviewer; read, not run

## History
- 2026-11-16 b14: created from OpenQodex
