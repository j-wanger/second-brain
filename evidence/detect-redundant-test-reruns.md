---
name: Flag test re-runs with no patch between them
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
Count redundant test re-runs offline: split the trace at each patch, normalise each test command to a runner-free key, keep the last run per key in each window, and flag the rest.

## Sources
- notes/items/arxiv-org-abs-2609-30725.md: detect_redundant_validation.py; runs after the fact, the agent never sees it

## History
- 2026-11-16 b52: created from the cost-inefficient behaviours paper
