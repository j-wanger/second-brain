---
name: Most model judges reported more tool-agent successes than humans did
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
On one agent's trajectories over 95 tool-use tasks, humans judged 70.53% successful; model judges agreed with humans 58.95 to 85.26% of the time, and most reported more successes, such as 81.05% for the best-agreeing judge.

## Sources
- sources/repos/icip-cas__LiveMCPBench.md: human_agreement CSV; one judge run per model; judges given human-annotated key points; the strongest agent models were not the most human-aligned judges

## History
- 2026-11-17 b132: created from the LiveMCPBench repository
