---
name: Skip a test by declaration, never by an early return
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Skip platform-specific tests with a declared skip or feature flag, never a runtime early return, because an early return records a pass without running anything.

## Sources
- notes/items/gh-max-sixty-worktrunk.md: tests/AGENTS.md

## History
- 2026-11-16 b37: created from worktrunk
