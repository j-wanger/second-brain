---
name: Each guard rule declares the events and tools it applies to
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Each policy declares in metadata the hook events and tools it applies to; the engine indexes policies by event and tool, so each intercepted action is checked only against the rules for that moment.

## Sources
- sources/repos/eqtylab__cupcake.md: engine/routing.rs; a context-injection policy declares UserPromptSubmit

## History
- 2026-11-17 b123: created from the cupcake repo study
