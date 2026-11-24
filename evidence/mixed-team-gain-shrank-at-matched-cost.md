---
name: Mixed-model team gains shrank against the best single team at matched cost
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
  - {to: alternate-comparable-models-per-step, as: evidence-}
  - {to: mix-models-only-of-comparable-quality, as: mixed}
---
Gains of planner-executor teams mixing models fell from +44 to +8 points (SWE-bench) and +28 to +7 (MCP-Atlas) when compared with the best single-model team at matched cost instead of a straight-line interpolation.

## Sources
- notes/items/arxiv-org-abs-2606-20629.md: AgentCARD Appendix B.4; 60-150 task subsets; strict-baseline gains sit inside the CI band

## History
- 2026-11-17 b84: created from AgentCARD
- 2026-11-17 b100: also attached as evidence- to alternate-comparable-models-per-step (mixed-model gains shrank at matched cost)
- 2026-11-24 b187: also attached as mixed to mix-models-only-of-comparable-quality (mixed teams still gained over the best single team at matched cost, but only +8 and +7, inside the CI band); kept on its two earlier ideas
