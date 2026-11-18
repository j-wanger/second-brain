---
name: Where no hook reaches an agent, a steering file tells it to load memory itself
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Where no hook reaches sub-agents, an always-included steering file says: an agent that does not see the wrapped preamble runs the render command once itself, reports and stops if it fails, and skips it when the preamble is present.

## Sources
- sources/repos/aerovato__operator-memory.md: packages/helper/src/templates/kiro.ts; the spec notes it depends on the agent following the line and being able to run the helper (unmeasured)

## History
- 2026-11-17 b110: created from the operator-memory repo study
- 2026-11-17 f-b110: moved from guard-survives-runtime-change to persist-state-before-context-loss (verifier b110, log 15633): it delivers memory context to sub-agents that hooks miss; it is no guard
