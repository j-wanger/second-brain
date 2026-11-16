---
name: Check a trajectory with guarded constraints and log violations by step
kind: technique
attached_to:
  - {to: label-first-unrecoverable-step, as: technique}
---
Normalize the trajectory into steps; each constraint has a guard (which step, role or tool it applies to) and an assertion, a code predicate or a model-checked rubric; output a step-indexed violation log as evidence for the diagnosis.

## Sources
- notes/items/arxiv-org-abs-2602-02475.md: AgentRx checker; generated Python runs in-process with a builtins allowlist, not a sandbox

## History
- 2026-11-16 b29: created from AgentRx
