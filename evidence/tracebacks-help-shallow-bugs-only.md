---
name: Tracebacks helped fix shallow bugs, not logic bugs
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence-}
  - {to: no-weighted-composite-score, as: evidence+}
---
On DebugBench, runtime feedback (tracebacks) helped models fix syntax and reference bugs but did not help, or hurt, on logic bugs.

## Sources
- notes/items/arxiv-org-abs-2401-04621.md: DebugBench Fig. 4; zero-shot single prompt, LeetCode problems only

## History
- 2026-11-16 b70: created from DebugBench
