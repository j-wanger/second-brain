---
name: "Secret placeholders must be unique, high-entropy and not substrings of each other"
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
When a proxy swaps secret placeholders by exact bytes, reject at setup a placeholder that equals its secret, duplicates another or is a substring of another, and require high-entropy values, since collisions cause wrong, skipped or blocked substitution.

## Sources
- sources/repos/earendil-works__gondolin.md: host/src/http/hooks.ts and docs/secrets.md

## History
- 2026-11-17 b122: created from the Gondolin repo note
