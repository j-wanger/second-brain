---
name: Run a placebo arm whose children copy their parent
aliases: [null mutation arm, noise-floor loop]
kind: technique
attached_to:
  - {to: many-comparisons-inflate-the-best, as: technique}
---
Run the same search schedule with each child an exact copy of its parent. Its best score shows how far selection on noise alone climbs; a variant that does not beat that is not a gain.

## Sources
- notes/items/gh-tejasvi-self-improving-agents-textbook-baselines.md: mode == 'placebo' in attempt(); the expected maximum of that many draws, 69%, matched the placebo best scores
- notes/items/doi-org-10-5281-zenodo-23720889.md: the note author proposes, after the preprint's placebo loops, one exact copy of the current best per generation, scored like the others, as a noise floor
- sources/repos/tejasvi__self-improving-agents-textbook-baselines.md: the DGM port's placebo mode keeps exact parent copies on the same schedule (read in code)

## History
- 2026-11-16 b6: created from the textbook-baselines study
- 2026-11-16 b7: Sources line from the textbook-baselines preprint; statement unchanged
2026-11-16 f-b7: preprint Sources line corrected: the per-generation copy is the note author's proposal, not the preprint's method (verifier b7)
- 2026-11-18 b158: Sources line from the textbook-baselines repo study; statement unchanged
- 2026-11-19 b170: moved from small-gaps-need-intervals to many-comparisons-inflate-the-best (consolidation): it measures how far the best of many noise-only candidates climbs, the many-comparisons claim, where its sibling best-of-archive-climbs-on-noise already sits; it is not an interval on one score
