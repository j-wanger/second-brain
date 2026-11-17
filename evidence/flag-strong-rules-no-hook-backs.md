---
name: Flag strongly worded rules that no hook backs
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Scan instruction files for strongly worded rules (NEVER or ALWAYS with a named command) and report each one that no hook or deny entry backs, so rules held only by text show apart from rules a tool holds.

## Sources
- notes/items/gh-yawlabs-ctxlint.md: hard-enforcement-missing rule; matches upper-case wording only, so lowercase "never" rules are skipped

## History
- 2026-11-16 f-b39: created from ctxlint (verifier b39, log 5414), moved from a Sources line on sort-rules-by-checker
