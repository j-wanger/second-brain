---
name: Diff the executed test set against the last good build
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Diff the set of tests the last good build executed against the current build's; a shrinking set under a green pipeline signals a filter bug, not a pass.

## Sources
- notes/items/claude-com-resources-articles-agentic-coding-is-straining-ci-heres-how-we-scaled.md: the on-call kit's silent-skip check, skills/triage/references/test-failures.md

## History
- 2026-11-16 b34: created from the on-call kit
