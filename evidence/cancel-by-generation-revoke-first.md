---
name: Cancel by generation and revoke grants before signalling
kind: technique
attached_to:
  - {to: delegation-never-raises-authority, as: technique}
---
Model cancellation as a tree rooted at the user request: increment the task generation before signalling workers, reject every result from a cancelled or replaced generation, and revoke grants before signalling so late work keeps no authority.

## Sources
- sources/repos/narumiruna__pi-extensions.md: docs/research/coding-agent-subagents-research.md; a design recommendation, unmeasured

## History
- 2026-11-18 b143: created from the pi-extensions repo study
