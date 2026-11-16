---
name: Best-of-n chosen by the evaluator inflates the score
aliases: [oracle selection]
kind: finding
attached_to:
  - {to: freeze-memory-before-scoring, as: evidence+}
---
Choosing the best of 3 generated tests by the benchmark's own evaluator added 8.6-10.2 points. That selection uses the grader during generation and cannot be deployed.

## Sources
- notes/items/arxiv-org-abs-2610-36584.md: Req2Test-Bench Sec. 5.5, a probe the authors label oracle selection

## History
- 2026-11-16 b9: created from Req2Test-Bench
