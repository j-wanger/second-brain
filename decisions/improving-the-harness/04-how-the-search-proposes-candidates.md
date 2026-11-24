---
id: improving-the-harness/4
theme: improving-the-harness
question: How the search proposes candidates
status: proposed
ideas:
- build-on-the-surviving-parent
- evolve-the-mutation-instructions
- mutation-reads-the-population
- optimize-related-tasks-together
- optimizer-prompts-omit-measurement
- pick-proposer-model-by-gain
- search-from-an-archive
- search-memory-as-tested-factors
- size-search-budget-in-proposals
loose:
- optimize-related-tasks-together
---
**Default:** Under a small evaluation budget, have each new candidate rewrite the best one so far, not the original [[build-on-the-surviving-parent]]. Show the proposer outcomes from every evaluated variant, not only the parent; parent selection stays as it was [[mutation-reads-the-population]]. Keep search memory as named factors each candidate has or lacks, testing each factor's effect on score before steering by it [[search-memory-as-tested-factors]]. Size the budget to buy enough proposals for the selection set [[size-search-budget-in-proposals]].
**Why:** Rewriting the seed throws away what the parent learned [[parent-inheritance-beat-seed-reset]], and a proposer that sees only the parent misses what other variants found [[population-evidence-beat-parent-only]].
**Changes when:** evaluations are cheap and run to thousands; then let the mutation instructions evolve with the candidates, since one fixed prompt loses diversity [[evolve-the-mutation-instructions]]. The alternative parent rule draws from an archive of varied variants [[search-from-an-archive]]; it has beaten greedy choice [[archive-beats-greedy-search]], but copy-only loops also climbed on noise [[best-of-archive-climbs-on-noise]], so which rule wins, at what budget, is open.

## History
- 2026-11-23: extracted verbatim from themes/improving-the-harness.md section 4; ideas placed by the principles dry run (review/principles/)
