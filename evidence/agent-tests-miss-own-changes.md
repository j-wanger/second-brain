---
name: Agents' own tests often did not run the agents' own changes
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
Agent-written tests raised diff coverage by 15.6 points (Java) and 9.6 (Python), but only in 35.9% and 22.5% of PRs; in 74.8% of non-improving Python PRs the added tests did not execute the agent's own changed lines.

## Sources
- notes/items/arxiv-org-abs-2607-18057.md: agents changed tests in 49.6% of PRs that change code under test; no per-agent breakdown
- sources/repos/SageSELab__Agentic-Pull-Request-Test-Coverage.md: side_by_side.tex: Python 24.8 to 34.5% (136 of 605 PRs improved), Java 70.5 to 86.1% (23 of 64); one-sided Wilcoxon, agents pooled

## History
- 2026-11-16 b13: created from the agentic PR coverage study
- 2026-11-17 b104: Sources line from the agentic PR coverage repo study
