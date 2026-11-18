---
name: A shell prefilter skips the hook's full parse on most calls
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
A pre-tool guard runs a pure shell case prefilter that exits in about 11 ms, and starts its full parser, measured at 35.6 ms, only when the payload could match; it blocks with exit 2.

## Sources
- notes/items/gh-tillmeier-claude-code-guardrails.md: git-staging-guard.sh and sql-guard.sh, timings in docs/git-staging-safety.md; called habit guards, not sandboxes

## History
- 2026-11-16 b47: created from the claude-code-guardrails study
