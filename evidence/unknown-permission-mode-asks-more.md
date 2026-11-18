---
name: An approval handler that cannot read the mode asks more, never less
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
A remote approval handler treats an unset permission mode as default so an unknown mode can only make it ask more; question and exit-plan tools always go to a human, and a denial tells the agent to stop and wait.

## Sources
- sources/repos/slopus__happy.md: packages/happy-cli/src/claude/utils/permissionHandler.ts; the SDK still applies the real configured mode; unmeasured

## History
- 2026-11-18 b156: created from the Happy repo study
