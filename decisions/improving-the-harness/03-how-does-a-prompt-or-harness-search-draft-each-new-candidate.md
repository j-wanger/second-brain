---
id: improving-the-harness/3
theme: improving-the-harness
question: How does a prompt or harness search draft each new candidate?
principle: Have each candidate rewrite the best so far rather than the seed when evaluations are few, and let the proposer read outcomes from every evaluated variant, not only the parent.
check: 'Read the search''s lineage records and config, and the proposer prompt for one recent proposal. PASS: each candidate''s parent id is the best-scoring candidate when it was proposed (or, above a stated budget, is drawn by a written archive rule); the budget is a multiple of the selection-set size and the run logged more than one proposal; the prompt includes outcomes of evaluated variants other than the parent, rejected ones included; and any carried-over memory is named factors each with a recorded score contrast. PARTIAL: lineage recorded but the parent rule unstated, or the run stopped after one proposal, or memory is free-text lessons or untested factors. GAP: candidates rewrite the seed each round, no lineage is recorded, or the prompt shows only the parent and its own failures.'
status: proposed
ideas:
- build-on-the-surviving-parent
- size-search-budget-in-proposals
- search-from-an-archive
- evolve-the-mutation-instructions
- mutation-reads-the-population
- search-memory-as-tested-factors
loose:
- optimize-related-tasks-together
- pick-proposer-model-by-gain
from:
- improving-the-harness/4
- improving-the-harness/5
audit: passes
---
**Default:** Have each candidate rewrite the best so far rather than the seed when evaluations are few, and let the proposer read outcomes from every evaluated variant, not only the parent. Few means tens of evaluations (the evidence used 8 to 12), set as a multiple of the selection-set size so the run buys several proposals, since a one-proposal run still reports a 'best'. The parent evidence comes from single-call task models whose seeds mostly hid rules; on public tasks the effect dropped. Keep the proposer's carried-over memory as named factors each tested against score; free-text summaries of past candidates are the weaker form.
**Why:** In a crossed factorial, inheriting the parent mattered more than richer failure feedback, and one system diagnosed from comparisons across tasks and agents rather than one failed task. A factor tested against score can be added, removed or varied, while a free-text lesson can rest on a mislabelled accept signal and cannot be ablated.
**Changes when:** Evaluations are cheap and run into the thousands: draw parents from an archive of varied variants weighted toward good and little-explored ones, and consider evolving the mutation instructions too; whether an archive beats greedy choice is disputed, so the budget where the parent rule flips is open. The incumbent changes often: one loop resets feedback history when a candidate wins (unmeasured); compare reset against carry-forward before keeping all history.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
