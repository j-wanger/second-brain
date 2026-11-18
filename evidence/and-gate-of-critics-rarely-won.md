---
name: "Requiring every critic to pass was rarely the best policy"
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Running every critic and verifying only if all pass (an AND-gate) was rarely the per-cell winner: it multiplies false-negative rates across critics and makes every candidate pay the full critic stack.

## Sources
- notes/items/arxiv-org-abs-2606-24453.md: qualitative explanation, no separate false-negative measurement; applies to hard blockers, not reviewers whose findings get fixed

## History
- 2026-11-16 b42: created from the Bayesian check-orchestration paper
