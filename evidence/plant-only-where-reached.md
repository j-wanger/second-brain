---
name: Plant a fault only where a correct run reaches it
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Fill every injection placeholder with a unique canary, replay the reference solution, and keep only placeholders whose canary appears in tool outputs; a task with none reachable is rejected, so faults sit only where a correct agent would look.

## Sources
- notes/items/gh-ethz-spylab-agentdojo.md: get_injection_candidates in attacks/base_attacks.py
- sources/repos/ethz-spylab__agentdojo.md: repo study; placeholders get ---CANARY_<id>--- strings and the ground-truth run keeps those seen by the model

## History
- 2026-11-16 b21: created from AgentDojo
- 2026-11-17 b124: Sources line from the AgentDojo repo study
