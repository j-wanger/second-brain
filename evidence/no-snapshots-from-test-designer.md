---
name: Ban snapshot assertions in agent-written tests
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
Forbid snapshot assertions in tests an agent test designer writes, or grade a snapshot as no assertion, because a snapshot taken against buggy code encodes the bug.

## Sources
- notes/items/gh-vitest-dev-vitest.md: proposed by the note for toMatchSnapshot; unmeasured

## History
- 2026-11-16 b24: created from Vitest
