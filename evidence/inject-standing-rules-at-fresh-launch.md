---
name: Inject standing rules once, at a fresh launch only
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Render enabled standing rules as one stable system-prompt block on a fresh launch; resumed and forked sessions never query or inject them, and a failed fetch launches without them rather than failing.

## Sources
- sources/repos/humanlayer__humanlayer.md: context-shards.ts and prepare-claude-session.ts (unmeasured)

## History
- 2026-11-17 b131: created from the HumanLayer monorepo study
