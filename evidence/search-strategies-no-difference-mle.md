---
name: Search strategies made no significant difference in ML engineering
kind: finding
attached_to:
  - {to: dont-prescribe-the-investigation, as: evidence+}
---
On ML-engineering tasks, Chain, Greedy, UCB1 and Best-of-N search gave no significant difference in medal rate (3-4 seeds, paired bootstrap).

## Sources
- notes/items/machinelearning-apple-com-research-harness-autonomous-ml-engineering.md: Section 4; wide CIs

## History
- 2026-11-16 b61: created from Apple's minimal ML-engineering harness paper
- 2026-11-16 f-b61: moved from search-from-an-archive to dont-prescribe-the-investigation (verifier b61, log 9463): the search runs over solution attempts within a task, not over the agent's own harness or prompts; added search scaffolding bought nothing
