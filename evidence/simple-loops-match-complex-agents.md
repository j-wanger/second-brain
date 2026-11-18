---
name: Simple retry loops matched complex agents at a fraction of the cost
aliases: [HumanEval cost frontier]
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
  - {to: ablation-ladder, as: evidence+}
---
Over five runs on one coding benchmark, raising temperature on retries scored 93.2% at $2.45 and plain retry 92.0% at $2.51, while a tree-search agent scored 88.0% at $134.50 and a reflection agent 87.8% at $3.90.

## Sources
- notes/items/arxiv-org-abs-2407-01502.md: Section 2, Table A1; the benchmark is saturated and easy, and the authors concede planning and reflection may matter on harder tasks
- sources/repos/benediktstroebl__agent-evals.md: plot_data_0409.csv run 1 on 164 tasks; the README warns LATS .jsonl accuracy is wrong for interrupted runs

## History
- 2026-11-16 b9: created from AI Agents That Matter
- 2026-11-17 b116: Sources line from the agent-evals repo note; statement unchanged
