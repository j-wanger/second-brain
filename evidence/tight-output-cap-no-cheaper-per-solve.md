---
name: "A tight output-token cap did not lower cost per solved task"
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
In coding runs, a tight max_tokens cap cut off a large share of attempts, few of which solved; capped runs spent less per attempt but bought proportionally fewer solves, so cost per solved task did not improve.

## Sources
- sources/repos/anthropics__skills.md: cost-optimization.md; the guide sets 64,000 for agentic work; cap values not stated; second-hand guide figures from Anthropic's runs; models, task counts and trials not stated

## History
- 2026-11-17 b114: created from the anthropics/skills repo study
