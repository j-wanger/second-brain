---
name: A shrink-only ceiling on test volume
aliases: [test-line ratchet]
status: dropped
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Cap test volume with a shrink-only line ceiling held in CI; growth needs a per-change allocation record, so no agent can add test lines without one.

## Sources
- notes/items/gh-openclaw-openclaw-tree-main-agents-skills-test-audit.md: a ceiling of 6,322,351 test lines with 1,045 allocation records

## History
- 2026-11-16 b8: created from the test-audit skill
- 2026-11-16 f-b8: dropped (verifier b8: a repo-wide test-line ceiling limits content volume, not agent spend, and the note offers it as machinery to avoid)
