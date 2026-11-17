---
name: Rank files for review by static reach to entry points
kind: technique
attached_to:
  - {to: review-only-the-anomalies, as: technique}
---
Parse base and head without executing, compare declarations by hash so comment-only edits add nothing, and trace each changed declaration to entry points (pages, endpoints, jobs, commands); rank files for the reviewer by that reach.

## Sources
- notes/items/gh-winnin-farol.md: TypeScript compiler API, go/types or Python ast

## History
- 2026-11-17 b85: created from farol
