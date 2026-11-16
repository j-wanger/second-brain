---
name: Orchestration helped models that answer early and hurt investigators
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
  - {to: cost-beside-accuracy, as: evidence+}
---
A planner, specialists and verifier added 23 points for models that answer before looking (one 21.4 to 58.1) at about 4x cost, but cost investigating models about 5 points at 1.7x cost.

## Sources
- notes/items/arxiv-org-abs-2610-20959.md: Table 2; 7 models, 1,514 data-agent tasks, 95% bootstrap intervals over tasks

## History
- 2026-11-16 b30: created from Same Context, Different Agents
