---
name: Compare a search against cheap non-search baselines
aliases: [textbook moves, one-shot redesign, seed at k]
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Before crediting a search, compare it with feasible cheap baselines chosen for the claim, such as obvious hand fixes, one rewriting call or seed reruns at matched cost, on fresh tasks where the claim needs them.

## Sources
- notes/items/gh-tejasvi-self-improving-agents-textbook-baselines.md: harness/grid/, exp/oneshot_redesign*.py, exp/lineage_ablate.py; fresh set of 232 problems no loop saw
- notes/items/doi-org-10-5281-zenodo-23720889.md: preprint §5.2; four of five one-shot redesigns by a strong model raised the cap with no evaluation feedback, so failure logs were not needed
- notes/items/arxiv-org-abs-2407-01502.md: retry up to 5 times at temperature 0, warming (temperature 0, 0.3, 0.5) and escalation through stronger models as cost-matched baseline arms
- notes/items/arxiv-org-abs-2407-21787.md: a variant must beat the baseline sampled k times at matched compute, not only sampled once (inferred, unmeasured)
- sources/repos/benediktstroebl__agent-evals.md: warming retries at temperature 0.0, 0.3 then 0.5; escalation climbs a fixed model ladder; both stop at the first example-test pass

## History
- 2026-11-16 b6: created from the textbook-baselines study
- 2026-11-16 b7: Sources line from the textbook-baselines preprint; statement unchanged
- 2026-11-16 b9: Sources line from AI Agents That Matter; statement unchanged
- 2026-11-16 b16: Sources line from Large Language Monkeys; statement unchanged
- 2026-11-17 b116: Sources line from the agent-evals repo note; statement unchanged
- 2026-11-27 evaluation closeout: statement revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
