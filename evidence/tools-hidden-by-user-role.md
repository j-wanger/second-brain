---
name: Hide tools the user could not call, then gate the rest by approval
kind: technique
attached_to:
  - {to: agent-reads-with-askers-access, as: technique}
---
Hide from the agent every tool the signed-in user could not call themselves, then require human approval for tools classed as needing it. An approval allows one execution and never widens the user's permissions.

## Sources
- sources/repos/langfuse__langfuse.md: web/src/features/in-app-agent/README.md and mcpPolicy.ts, an exhaustive per-tool auto or approval map (unmeasured)

## History
- 2026-11-18 b138: created from the langfuse repo study
