---
name: Require a reason per suppression and list rules that never fired
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
A checker accepts a suppression only with a stated reason, and its report lists the rules that never fired, so silenced and idle rules both stay visible.

## Sources
- notes/items/gh-yawlabs-ctxlint.md: ctxlint's suppression and report behaviour

## History
- 2026-11-16 b39: created from ctxlint
