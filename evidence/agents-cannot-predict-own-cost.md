---
name: Agents could not predict their own token cost
aliases: [cost self-prediction]
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
---
Asked to estimate their token cost before a task, agents did poorly: correlation peaked at 0.39, every model underestimated, input tokens most, and some spent more on the estimate than on the task.

## Sources
- notes/items/arxiv-org-abs-2604-22750.md: Section 6 and Appendix C
- sources/repos/LongjuBai__agent_token_consumption_analysis.md: the paper's analysis repo: the estimator explores with normal tools but may not fix, then outputs predicted tokens and confidence; README calls it weak-to-moderate, best for output tokens, fit only for rough budgeting

## History
- 2026-11-16 b9: created from the agent token consumption paper
- 2026-11-17 b98: Sources line from the paper's analysis repo
