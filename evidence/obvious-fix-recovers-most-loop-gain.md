---
name: One obvious fix recovered most of a self-improvement loop's gain
aliases: [textbook move baseline]
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
  - {to: search-from-an-archive, as: evidence-}
---
One fix bundle for a too-small output cap (16k cap, answer every tool call, re-prompt after truncation, 40-turn limit) took fresh pass rate from 65.9% to 86.9%: about 90% of the best loop agent's gain, at under half its cost.

## Sources
- notes/items/gh-tejasvi-self-improving-agents-textbook-baselines.md: the best loop agent still led hand-applied fixes by 1 to 5 points; 4 of 5 one-shot model redesigns also raised the cap; 1 to 9 loops per arm, one author
- notes/items/doi-org-10-5281-zenodo-23720889.md: preprint Table 3 and §5.1; move L gains +20.9 points; the cap caused empty turns, 28% of runs ending with no solution, so log stop reason and truncation per run before reading effects
- sources/repos/tejasvi__self-improving-agents-textbook-baselines.md: repo study of the paper sources; Haiku 5.5, 232 fresh problems, two runs each in one batch; contrasts across batches; does not transfer to gpt-oss-120b

## History
- 2026-11-16 b6: created from the textbook-baselines study
- 2026-11-16 b7: Sources line from the textbook-baselines preprint; statement unchanged
2026-11-16 f-b7: statement names move L as a bundle of four changes, not the cap raised alone (verifier b7); numbers unchanged
- 2026-11-18 b158: Sources line from the textbook-baselines repo study; statement unchanged
