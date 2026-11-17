---
name: Test whether spend buys accuracy within each task
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Rank a task's repeated runs into cost levels, from MinCost to MaxCost, and regress accuracy on cost level with a model fixed effect and the cheapest run as reference, so task difficulty does not pass for a cost effect.

## Sources
- sources/repos/LongjuBai__agent_token_consumption_analysis.md: multi_model_cost_level_accuracy_plots.py; the repo ships no results

## History
- 2026-11-17 b98: created from the agent token consumption analysis repo
