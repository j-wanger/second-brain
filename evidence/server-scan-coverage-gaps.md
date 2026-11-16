---
name: An unskippable guard still covers only what it matches
aliases: [push protection coverage]
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence-}
---
A server-side secret scan protected 465 of 534 provider patterns; some current key types and legacy formats were not covered, it never matched names or home paths, and pushes over 50 MB went unscanned.

## Sources
- notes/items/docs-github-com-en-code-security-how-tos-secure-your-secrets-prevent-future-leak.md: GitHub supported-patterns reference counted 2026-11-10; very large pushes may time out and pass; coverage changes over time

## History
- 2026-11-16 b7: created from GitHub push protection docs
