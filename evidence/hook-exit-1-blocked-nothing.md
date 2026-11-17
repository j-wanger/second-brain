---
name: A guard hook that refused with the wrong exit code blocked nothing
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
A guard hook that refused with exit 1 blocked nothing: 2 of 2 protected edits went through silently.

## Sources
- notes/items/dev-to-rulestack-claudemd-rule-vs-pretooluse-hook-both-held-5-of-5-then-the-user.md: 2 runs

## History
- 2026-11-16 b44: created from the rulestack CLAUDE.md rule vs hook post; a guard written with a common shell habit failed open
- 2026-11-16 f-b44: causal clause and Sources gloss on the harness exit-code rule removed (verifier b44, log 6337): the note gives the measured 2 of 2, not the rule
