---
name: Probe the repo before each workflow phase and check the artifact after it
kind: technique
attached_to:
  - {to: freeze-accepted-stages, as: technique}
---
Before each phase (spec, plan, tasks, implement), a read-only prober collects relevant files, conventions, dependencies and existing APIs; after it, a validator checks the artifact's references: paths exist, libraries are installed, task order is feasible, then tests and linters.

## Sources
- notes/items/arxiv-org-abs-2604-05278.md: Spec Kit Agents Sec. 3.2; the paper does not say how much validation is code and how much a model

## History
- 2026-11-17 b72: created from Spec Kit Agents
