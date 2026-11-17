---
name: Higher effort multiplies cost on tasks every level solves
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
On tasks every effort level solves, cost rose with effort up to 42x; input tokens carried 69-91% of cost on one benchmark because trajectories lengthened. Effort acted as a multiplier, not a budget cap.

## Sources
- notes/items/arxiv-org-abs-2610-34491.md: Sec. 3.2; 42x is the maximum over eight models and four benchmarks
- sources/repos/KaiserWhoLearns__ReasoningEffortLLM.md: the paper's code README restates the 42x maximum on tasks every level solves; 8 models, 4 benchmarks, costs from tokens and a fixed price table

## History
- 2026-11-16 b19: created from the reasoning-effort economics paper
- 2026-11-17 b97: Sources line from the paper's code repo
