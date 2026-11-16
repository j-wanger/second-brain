---
name: Each output filter carries its own input and expected-output tests
kind: technique
attached_to:
  - {to: tests-own-their-data, as: technique}
---
Write each output filter as a declarative file (lines to strip, a line cap, what to print when empty) that carries its own inline input and expected-output test cases.

## Sources
- notes/items/gh-rtk-ai-rtk.md: one CLI's TOML filters; read, not run

## History
- 2026-11-16 b14: created from rtk
