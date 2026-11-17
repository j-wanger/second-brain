---
name: False-alarm rules for detecting weakened tests
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
When detecting weakened tests, parse both sides and compare whole files, not changed lines; key tests by qualified name so a test moving files is a move; count constant-only asserts as removed; ignore skips inside newly added tests.

## Sources
- notes/items/gh-mykytastel-repopilot.md: RepoPilot's integrity scan, accounting and marker rules (read in code)

## History
- 2026-11-16 b46: created from RepoPilot
