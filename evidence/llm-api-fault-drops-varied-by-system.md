---
name: Under LLM-API fault injection, performance drops across multi-agent systems ranged widely, which the authors tie to implementation, not model
kind: finding
attached_to:
  - {to: plant-a-fault-to-run-the-recovery-path, as: evidence+}
---
Injecting faults at the LLM API layer, AgentChaos reported performance drops ranging from 0.87% (Mini-SE) to 49.66% (MapCoder), concluding that robustness depends on system implementation rather than model capability.

## Sources
- sources/web/arxiv-2608-06790.md: the low 0.87% Mini-SE drop reflects a low fault-free pass@1 and many LLM calls per task, not robustness; injection at the LLM API layer only; drops counted over triggered tasks only

## History
- 2026-11-24 b184: created; evidence+ on plant-a-fault-to-run-the-recovery-path: planted faults exposed robustness differences fault-free scores do not show
