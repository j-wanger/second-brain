---
name: A paper's cost-aware selection was plain mean score in its code
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A self-improving agent paper selects agents by a weighted utility of score, cost and time, but its released code selects by mean benchmark score only, so cost and time do not drive selection.

## Sources
- notes/items/arxiv-org-abs-2504-15228.md: runner.py select_base_agent uses score_type mean_score; the note's code reading; the paper's run may have used another revision

## History
- 2026-11-16 b67: created from the SICA paper
