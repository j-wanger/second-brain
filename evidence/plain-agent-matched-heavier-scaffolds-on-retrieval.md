---
name: A plain agent loop matched heavier scaffolds on context retrieval
kind: finding
attached_to:
  - {to: dont-prescribe-the-investigation, as: mixed}
---
With GPT-5 on a context-retrieval benchmark, Pass@1 ranged from 0.452 (Agentless) to 0.512 (Prometheus), and the plain mini-SWE-agent matched or beat the heavier scaffolds on context metrics.

## Sources
- notes/items/arxiv-org-abs-2602-05892.md: ContextBench results, 1,136 tasks from 66 repositories

## History
- 2026-11-17 b80: created from ContextBench
- 2026-11-17 f-b80: also attached as evidence- (verifier b80, log 12254): on Pass@1 the heaviest staged scaffold (Prometheus) won and fixed-pipeline Agentless was lowest
- 2026-11-18 x: attached both for and against dont-prescribe-the-investigation; now one mixed attachment (owner ruling: mixed type)
