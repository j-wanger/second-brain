---
name: Turning reasoning on bought small, unstable accuracy gains
aliases: [thinking tokens versus accuracy]
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
  - {to: small-gaps-need-intervals, as: evidence+}
---
Qwen3-32B with reasoning on versus off: HumanEval Pro 71.1% to 76.5% (significant in 2 of 5 runs), MBPP Pro 68.1% to 69.5% (0 of 5) at median 2,221 thinking tokens, BugsInPy 3.5% to 7.9% (4 of 5).

## Sources
- notes/items/arxiv-org-abs-2610-36952.md: Section 4.1; 4-bit quantized 32B open model, function-level Python tasks; BugsInPy absolute accuracy under 8%

## History
- 2026-11-16 b10: created from the reasoning-cost study
