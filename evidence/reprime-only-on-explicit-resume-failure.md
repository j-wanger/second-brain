---
name: Re-prime a resumed session only on the explicit cannot-resume error
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Load a memory slice once into a saved agent session and resume it for each question; re-prime automatically only on the explicit session-not-found error, and surface any other failure as-is rather than pay for a fresh prime.

## Sources
- sources/repos/thedotmack__claude-mem.md: src/services/worker/knowledge/KnowledgeAgent.ts and docs/public/usage/knowledge-agents.mdx (unmeasured)

## History
- 2026-11-18 b159: created from the claude-mem repo study
