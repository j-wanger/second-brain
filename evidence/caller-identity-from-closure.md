---
name: Bind the delegating caller's identity in code, not from model input
kind: technique
attached_to:
  - {to: delegation-never-raises-authority, as: technique}
---
Give each agent's delegation tools its identity by closure, never as a model-supplied argument, and let it address only its own descendants; enforce depth and a shared concurrency cap in code.

## Sources
- sources/repos/championswimmer__pi-subagent-manager.md: src/orch/tools.ts and manager.ts; waiting parents count toward the cap (unmeasured)

## History
- 2026-11-17 b118: created from the pi-subagent-manager repo study
