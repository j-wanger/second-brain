---
name: Trim old tool results, then clear them under pressure
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Trim each old tool result over 4,000 characters to its first and last 1,500; if context is still about 50% full with 50,000 prunable characters, replace them with a placeholder. Never prune the last three assistant turns.

## Sources
- sources/repos/openclaw__openclaw.md: docs/concepts/session-pruning.md and tool-result-truncation.ts (unmeasured)

## History
- 2026-11-18 b147: created from the OpenClaw repo study
