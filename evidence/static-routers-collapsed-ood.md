---
name: Static trained routers fell below random out of distribution
kind: finding
attached_to:
  - {to: match-compute-to-difficulty, as: evidence-}
---
Static trained routers at about 46 to 47 in distribution fell out of distribution to 13.07 (TF-IDF+MLP), 28.98 (LogReg) and 32.95 (RouteLLM-MF), below random at 40.34; online bandits reached 53.98 to 55.11.

## Sources
- sources/repos/alphaXiv__agent-as-a-router-c4474ce1.md: ood176 baseline table, n=176; ID columns copied from a provided table; static-router halves come from different runs; random is a mean over 10 seeds

## History
- 2026-11-17 b112: created from the agent-as-a-router repo study
