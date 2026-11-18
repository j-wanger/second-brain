---
name: The best score in an archive climbs on noise alone
aliases: [placebo loop result, selection gain vs fresh gain]
kind: finding
attached_to:
  - {to: preregister-runs-keep-failures, as: evidence+}
  - {to: search-from-an-archive, as: evidence-}
  - {to: many-comparisons-inflate-the-best, as: evidence+}
---
Loops whose children were exact copies of their parents reported best scores of 68-70% against a seed at 62.5% (plus or minus 2.8). On its selection set, a best-of-archive score carried about seven points of pure noise.

## Sources
- notes/items/gh-tejasvi-self-improving-agents-textbook-baselines.md: six placebo loops on LiveCodeBench; selection gain exceeded gain on a fresh set in every self-improvement loop, by about four points on average (not significant per loop)
- notes/items/doi-org-10-5281-zenodo-23720889.md: the preprint of the same study, §3; placebo best scores 68-70% match the order-statistics prediction of 69%
- sources/repos/tejasvi__self-improving-agents-textbook-baselines.md: repo study; six placebo loops, predicted order-statistics maximum 69% from 254 seed evaluations

## History
- 2026-11-16 b6: created from the textbook-baselines study
- 2026-11-16 f6: source limit "(not significant per loop)" restored (verifier b6)
- 2026-11-16 b7: attached as evidence+ to many-comparisons-inflate-the-best (new idea; same finding, selection among many copies)
- 2026-11-16 b7: Sources line from the textbook-baselines preprint; statement unchanged
- 2026-11-18 b158: Sources line from the textbook-baselines repo study; statement unchanged
