---
name: One obvious fix recovered most of a self-improvement loop's gain
aliases: [textbook move baseline]
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
  - {to: search-from-an-archive, as: evidence-}
---
Most of a self-improvement loop's gain fixed one failure, a too-small output cap. Raising it alone took fresh pass rate from 65.9% to 86.9%, about 90% of the best loop agent's gain at under half its cost per task.

## Sources
- notes/items/gh-tejasvi-self-improving-agents-textbook-baselines.md: the best loop agent still led hand-applied fixes by 1 to 5 points; 4 of 5 one-shot model redesigns also raised the cap; 1 to 9 loops per arm, one author

## History
- 2026-11-16 b6: created from the textbook-baselines study
