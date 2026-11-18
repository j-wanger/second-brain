---
name: Split a cost change into per-turn price and workload
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Split a run's cost change into model or runner cost per turn or token, flat across runs of one model and effort, and workload cost, via cost per unit of work; both flat means the headline gap is workload variance.

## Sources
- sources/repos/fullsend-ai__agent-eval-harness.md: skills/eval-run/prompts/analyze-results.md

## History
- 2026-11-17 b126: created from the agent-eval-harness repo study
