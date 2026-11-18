---
name: The best-agreeing model judges reported more tool-agent successes than humans
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
On one agent's trajectories over 95 tool-use tasks, humans judged 70.53% successful; model judges agreed with humans 58.95 to 85.26% of the time. The best-agreeing judges over-reported (81.05% for the top one); most others reported fewer successes than humans.

## Sources
- sources/repos/icip-cas__LiveMCPBench.md: human_agreement CSV; one judge run per model; judges given human-annotated key points; the strongest agent models were not the most human-aligned judges

## History
- 2026-11-17 b132: created from the LiveMCPBench repository
- 2026-11-18 f-b132: name and statement no longer say most judges over-reported; in the CSV only 4 of 10 judges exceed the human 70.53% (verifier b132, log 18222)
