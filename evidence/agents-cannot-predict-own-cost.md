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

## History
- 2026-11-16 b9: created from the agent token consumption paper
