---
name: Split each run into equal phases and price every round by token type
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Split each agent run's rounds into 5 equal phases and price every round by token type (non-cached input, cache write, cache read, output), non-cached input being prompt tokens minus cache reads, to see where a run's cost goes.

## Sources
- sources/repos/LongjuBai__agent_token_consumption_analysis.md: token_cost_ratio_analysis.py, PHASES and PRICING tables; the repo ships no results

## History
- 2026-11-17 b98: created from the agent token consumption analysis repo
