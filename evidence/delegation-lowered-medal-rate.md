---
name: Delegating to subagents lowered an ML agent's medal rate
kind: finding
attached_to:
  - {to: fan-out-only-for-separable-work, as: evidence+}
---
Delegation to a subagent dropped medal rate from 55.7% to 45.2%, and broadcast plus three parallel workers reached 33.3%; no added orchestration beat the single-session base.

## Sources
- notes/items/machinelearning-apple-com-research-harness-autonomous-ml-engineering.md: Table 1; 3-4 seeds

## History
- 2026-11-16 b61: created from Apple's minimal ML-engineering harness paper
