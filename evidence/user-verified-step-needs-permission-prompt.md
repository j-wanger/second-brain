---
name: The model cannot mark a user-verified step done itself
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Mark workflow steps done with echo sentinels; put the user-verification sentinel behind a permission prompt so only the user can confirm it, and block subagents from emitting any sentinel or advancing workflow state.

## Sources
- sources/repos/nirecom__agents.md: settings.json ask rule, hooks/block-subagent-sentinels.js (unmeasured)

## History
- 2026-11-18 b144: created from the nirecom/agents repo
