---
name: With simulated users in four customer-service domains, capping agents at one to three questions cut attention cost 36-73% and kept 86-94% of reward
kind: finding
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: evidence+}
---
Across eight LLMs and four customer-service domains with simulated users, limiting agents to one to three questions cut user-attention cost by 36-73% keeping 86-94% of the reward of unlimited questions; checking questions against users' earlier answers cut another 13%.

## Sources
- sources/web/arxiv-2610-24411.md: simulated users, not unattended coding agents; attention cost scored by an LLM judge that human annotators agreed with 75% of the time on which conversation needed more effort

## History
- 2026-11-24 b189: created from the question-budget paper, against ask-before-acting-when-ambiguous
