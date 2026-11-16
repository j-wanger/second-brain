---
name: Checks proposed from priors, not failures, mostly could not fail
aliases: [lint-skewed retrospectives]
kind: finding
attached_to:
  - {to: error-analysis-before-evaluators, as: evidence+}
---
In retrospectives, 18 of 19 proposals not driven by session experience were lint checks the skill text pushed. Only 9 of 38 executable checks could fail in the task environment; a prior-driven pre-commit config was never read or run.

## Sources
- notes/items/arxiv-org-abs-2610-34938.md: retrospective-adaptation study; 125 proposals coded by two model coders with human adjudication (kappa 0.67 trigger, 0.84 mechanism)

## History
- 2026-11-16 b6: created from the retrospective-adaptation study
