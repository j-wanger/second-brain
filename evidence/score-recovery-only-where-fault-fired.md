---
name: Score recovery only on runs where the planted fault fired
kind: technique
attached_to:
  - {to: plant-a-fault-to-run-the-recovery-path, as: technique}
---
After a fault-injection run, check the trace for a fault event; if none fired, mark the task untriggered and exclude it, so the robustness score counts only runs that actually met the fault.

## Sources
- sources/web/arxiv-2608-06790.md: AgentChaos, injecting faults at the LLM API layer of multi-agent systems

## History
- 2026-11-24 b184: created; require-the-arm-fired states a specific two-arm, 2-of-3-runs rule this source does not give, so a separate technique on plant-a-fault-to-run-the-recovery-path
