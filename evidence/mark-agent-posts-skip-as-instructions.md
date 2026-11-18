---
name: Mark the agent's own posts and skip them as instructions
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
When an agent posts through the operator's own account, tag each post with an invisible marker and ignore marked posts when reading new instructions, so the agent never answers itself in a loop.

## Sources
- sources/repos/common-pattern__claudeflow.md: internal/forge/forge.go AgentMarker, an HTML comment; an author filter cannot separate agent from operator; unmeasured

## History
- 2026-11-17 b120: created from the claudeflow repo study
