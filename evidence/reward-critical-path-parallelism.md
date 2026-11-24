---
name: Train an orchestrator to fan out by critical-path latency, rewarding parallelism and penalizing subagents that do not finish
kind: technique
attached_to:
  - {to: fan-out-only-for-separable-work, as: technique}
---
Count an orchestrated run's latency in critical steps, each stage lasting as long as its slowest subagent; reward parallelism to avoid serial collapse to one agent, and reward subagent finish rate to prevent spurious parallelism.

## Sources
- sources/web/arxiv-2602-02276.md: Kimi K2.5 Agent Swarm technical report (vendor); a trained orchestrator with frozen subagents on search tasks, not shared-code writing

## History
- 2026-11-24 b184: created; technique on fan-out-only-for-separable-work: a trained way to spawn subagents only where they shorten the critical path and finish
