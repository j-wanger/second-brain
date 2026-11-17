---
name: Run every option on every case to see their overlap
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
When comparing options, run each on every case; a short-circuit rollout that tries the next option only when cheaper ones fail saves cost but hides which options could each solve a case.

## Sources
- notes/items/arxiv-org-abs-2607-19338.md: CodeRescue short_circuit_runner.py against run_benchmark_exhaustive.py

## History
- 2026-11-16 b51: created from CodeRescue
