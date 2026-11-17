---
name: A guard hook that refused with the wrong exit code blocked nothing
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
A guard hook that refused with exit 1 blocked nothing: 2 of 2 protected edits went through silently, because the harness blocks only on exit 2 or a JSON deny.

## Sources
- notes/items/dev-to-rulestack-claudemd-rule-vs-pretooluse-hook-both-held-5-of-5-then-the-user.md: 2 runs; exit 1 is a non-blocking error in that harness

## History
- 2026-11-16 b44: created from the rulestack CLAUDE.md rule vs hook post; a guard written with a common shell habit failed open
