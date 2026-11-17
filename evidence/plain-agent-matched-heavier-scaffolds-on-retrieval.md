---
name: A plain agent loop matched heavier scaffolds on context retrieval
kind: finding
attached_to:
  - {to: dont-prescribe-the-investigation, as: evidence+}
---
With GPT-5 on a context-retrieval benchmark, Pass@1 ranged from 0.452 (Agentless) to 0.512 (Prometheus), and the plain mini-SWE-agent matched or beat the heavier scaffolds on context metrics.

## Sources
- notes/items/arxiv-org-abs-2602-05892.md: ContextBench results, 1,136 tasks from 66 repositories

## History
- 2026-11-17 b80: created from ContextBench
