---
name: Run a gate judge as a bare single-turn call
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Run a gate's model judge as a single-turn call with every tool disallowed, thinking off, no project or user settings loaded and no persisted session, so it cannot act or be steered by the project's configuration.

## Sources
- sources/repos/nizos__tdd-guard.md: src/validation/models/ClaudeAgentSdk.ts (unmeasured)

## History
- 2026-11-18 b144: created from the TDD Guard repo
