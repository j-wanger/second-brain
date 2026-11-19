---
name: Rubric-judged selection beat baselines; agent-written tests selected worst
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
  - {to: coverage-then-selection, as: evidence+}
---
Selecting among 16 patches, a rubric judge reached 40.6% against 37.1% for the best baseline on one model and 54.2% against 50.2% on another; executed agent-written tests scored 33.6 and 49.0; oracle selection 51.4 and 65.6.

## Sources
- notes/items/arxiv-org-abs-2601-04171.md: Figure 2; one artifact model, no human labels, about 4 points

## History
- 2026-11-16 b50: created from Agentic Rubrics
- 2026-11-19 b170: moved from measure-checker-on-a-panel to coverage-then-selection (consolidation): the arms are selectors among 16 sampled patches against an oracle pick, the coverage-versus-selection comparison; it stays on independent-verifier
