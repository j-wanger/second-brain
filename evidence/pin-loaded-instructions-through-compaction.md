---
name: Protect activated instructions from compaction
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Once on-demand instructions (a skill body) are loaded, exempt them from compaction and skip loading them again if re-activated.

## Sources
- notes/items/gh-agentskills-agentskills.md: Agent Skills client implementation guide

## History
- 2026-11-16 b10: created from the Agent Skills spec
