---
name: "Five prompts beat five temperature samples"
kind: finding
attached_to:
  - {to: union-of-checkers-catches-more, as: evidence+}
  - {to: coverage-then-selection, as: evidence+}
---
Generating tests with five different prompts beat five samples at temperature 1.0: top-1 166 against 146, oracle 197 against 173; the pass@5 oracle (44%) exceeded the ranker (37%).

## Sources
- notes/items/arxiv-org-abs-2502-05368.md: Table 10; one run each

## History
- 2026-11-16 b55: created, from the Otter paper note
- 2026-11-16 b55: attached evidence+ to coverage-then-selection: the pass@5 oracle beat the ranker
