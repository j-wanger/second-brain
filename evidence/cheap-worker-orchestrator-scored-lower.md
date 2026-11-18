---
name: "A cheap-worker orchestrator cost about half the solo model for a lower score"
kind: finding
attached_to:
  - {to: fan-out-only-for-separable-work, as: evidence-}
---
On work larger than any context window, an orchestrator with cheap workers cost about half the frontier model solo, for a lower score; on routine search it paid as tail insurance but reversed on the harder full set.

## Sources
- sources/repos/anthropics__skills.md: cost-optimization.md; second-hand guide figures from Anthropic's runs; models, task counts and trials not stated

## History
- 2026-11-17 b114: created from the anthropics/skills repo study
