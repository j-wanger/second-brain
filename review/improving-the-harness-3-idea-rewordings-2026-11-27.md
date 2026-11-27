# improving-the-harness/3: governing-idea rewordings and metadata inventory (2026-11-27)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md (owner answer "Agreed"). Targets are the active items in Coverage().items; merge-variants-by-behaviour and weight-parents-by-descendants also have dropped concepts/ archives, untouched. Signed ideas go through ./sb propose and owner acceptance at the improving-the-harness theme closeout; unsigned ones are direct statement edits with History then. Signed and READ records, all live decision bundles, the agreement cache and the improving-the-harness/1 and /2 queues are unchanged. The 2026-11-19 owner ruling in search-from-an-archive's Notes is kept verbatim. Metadata fields are in review/improving-the-harness-3-metadata-2026-11-27.json only.

## build-on-the-surviving-parent (idea; signed (agreed 2026-11-16); concepts/build-on-the-surviving-parent.md)
- Conflict: its statement makes building on the best so far the rule under a small budget; improving-the-harness/3 allows the current best, another earlier version, a draft, a restart or a combination as fits, with the bounded study's limits (rules hidden from seeds, smaller public-task effect).
- Current (32 words): "Under a small evaluation budget, have each new candidate rewrite the best one so far rather than the original. Inheriting the parent can matter more than giving the proposer richer failure feedback."
- Draft (38 words): "Building on the best candidate so far, rather than rewriting the original each round, can preserve useful work under a small budget; inheriting the parent mattered more than richer failure feedback in one study. Other parents remain valid."
- Display name: "Under a small budget, building on the best so far can beat restarting" (slug kept; current "Under a small budget, build on the best so far, not the original")
- Path: ./sb propose and owner acceptance at the theme closeout.

## search-from-an-archive (idea; signed (agreed 2026-11-16); concepts/search-from-an-archive.md)
- Conflict: its statement prescribes drawing parents from an archive rather than only improving the best; improving-the-harness/3 makes an archive optional and keeps the 2026-11-19 owner ruling that an archive-specific benefit needs evidence varying or removing the archive.
- Current (40 words): "When an agent searches over its own harness or prompts, keep varied variants in an archive and draw parents from it, weighting good and little-explored ones, rather than only improving the current best. Whether it beats greedy search is disputed."
- Draft (37 words): "When an agent searches over its own harness or prompts, keeping varied variants and sometimes drawing parents from them can aid exploration; it is optional, and an archive-specific benefit needs evidence that varies or removes the archive."
- Display name: "A search may draw parents from an archive of varied variants" (slug kept; current "Self-improvement search draws parents from an archive, not only the best")
- Path: ./sb propose and owner acceptance at the theme closeout.

## evolve-the-mutation-instructions (idea; signed (agreed 2026-11-17); concepts/evolve-the-mutation-instructions.md)
- Conflict: its statement says one fixed mutation prompt loses diversity as fact; improving-the-harness/3 treats learned proposal instructions as an option justified by value, and the flattening is the authors' account in one study.
- Current (36 words): "Applied to the proposal step: let the instructions that produce mutations evolve with the candidates, since one fixed mutation prompt loses diversity and its gains flatten. Its value is shown only with thousands of cheap evaluations."
- Draft (39 words): "Applied to the proposal step: the instructions that produce mutations can evolve with the candidates; in one study a fixed mutation prompt's gains flattened, the authors' account; that study used thousands of cheap evaluations, a scale, not a threshold."
- Display name: "Mutation instructions can evolve along with the candidates" (slug kept; current "Evolve the mutation instructions along with the candidates")
- Path: ./sb propose and owner acceptance at the theme closeout.

## mutation-reads-the-population (idea; signed (agreed 2026-11-16); concepts/mutation-reads-the-population.md)
- Conflict: its statement has the proposer read every evaluated variant; improving-the-harness/3 selects, summarizes or retrieves the evidence the next proposal needs, with neither the whole population nor parent-only feedback universally required.
- Current (37 words): "Applied to the proposal step: the agent proposing the next change reads outcomes from every evaluated variant on the task, including those never eligible as parents, not only the chosen parent. Parent selection stays as it was."
- Draft (39 words): "Applied to the proposal step: the proposer can read outcomes from other evaluated variants, including those never eligible as parents, not only the chosen parent, selected or summarized as the next proposal needs. Parent selection stays as it was."
- Display name: "The mutation step can read evidence from the wider population" (slug kept; current "The mutation step reads evidence from the whole population")
- Path: ./sb propose and owner acceptance at the theme closeout.

## search-memory-as-tested-factors (idea; signed (agreed 2026-11-16); concepts/search-memory-as-tested-factors.md)
- Conflict: its statement makes tested named factors the memory form and free text the weaker form; improving-the-harness/3 allows summaries, lessons, hypotheses and factors, supports claimed effects with appropriate evidence, existing or new, without automatic causal inference, and does not presume prose untestable.
- Current (40 words): "When a search over programs or prompts keeps memory of past candidates, store named factors each candidate has or lacks, and test each factor's effect on score before steering by it. Free-text summaries of past candidates are the weaker form."
- Draft (36 words): "A search's memory of past candidates can hold summaries, lessons, hypotheses or named factors. Support a claimed effect with appropriate evidence, existing or new, without inferring cause from score correlation; ablation is one way to investigate."
- Display name: "Search memory may hold summaries, lessons, hypotheses or factors, with claimed effects evidenced" (slug kept; current "A search remembers named factors whose effect is tested, not summaries of past candidates")
- Path: ./sb propose and owner acceptance at the theme closeout.

## size-search-budget-in-proposals (idea; no direct record; concepts/size-search-budget-in-proposals.md)
- Conflict: its statement scales the budget with the selection-set size to buy enough proposals; improving-the-harness/3 sets the budget for the likely value with no proposal count or multiple, records how much exploration happened; one proposal may be adequate but does not establish a broad search.
- Current (37 words): "Set a self-improvement search's evaluation budget so it buys enough proposals, scaling it with the size of the selection set. A budget too small for the set stops after one proposal yet still reports a best candidate."
- Draft (36 words): "Set a search's budget for the likely value of its exploration, with no fixed proposal count or selection-set multiple. One proposal may be adequate but does not establish a broad search, so report how much happened."
- Display name: "Size a search budget by the exploration it buys, and record how much happened" (slug kept; current "Size a search budget by the proposals it buys, not by a default")
- Path: direct statement edit with History at the theme closeout.

## optimize-related-tasks-together (idea; no direct record; concepts/optimize-related-tasks-together.md)
- Conflict: its statement says a shared search need not lose to dedicated runs; the supporting comparison reran only the problems where the shared search did best, and improving-the-harness/3 requires checking transfer and regressions.
- Current (37 words): "When optimizing a prompt or program for many related tasks, one search over all of them can carry what it learns on one task to the others, and need not lose to a dedicated run per task."
- Draft (36 words): "When optimizing a prompt or program for many related tasks, one search over all of them can carry what it learns between tasks; check transfer and regressions, since evidence that it matches dedicated runs is selective."
- Display name: unchanged ("One search over related tasks can share what it learns across them")
- Path: direct statement edit with History at the theme closeout.

## pick-proposer-model-by-gain (idea; no direct record; concepts/pick-proposer-model-by-gain.md)
- Conflict: its statement prescribes a gain-rewarded bandit over a fixed model or a uniform mix; improving-the-harness/3 makes no bandit or model rotation mandatory and warns that win rate alone can reflect easier opportunities or noise.
- Current (39 words): "When a search can call several proposer models, pick the model for each proposal by a bandit rewarded only by the improvements its past proposals made, optionally blended with cost, rather than one fixed model or a uniform mix."
- Draft (35 words): "When a search can call several proposer models, a bandit rewarded by past improvements, optionally blended with cost, is one way to choose each proposal's model; win rate alone can reflect easier opportunities or noise."
- Display name: "A bandit over past gains is one way to pick each proposal's model" (slug kept; current "Pick each proposal's model by the gains its past proposals earned")
- Path: direct statement edit with History at the theme closeout.

## archive-beats-greedy-search (evidence; no direct record; evidence/archive-beats-greedy-search.md)
- Conflict: its opening states as general that a varied pool beat greedy choice; the results come from two studies without significance tests, and improving-the-harness/3 keeps archives optional.
- Current (32 words): "Drawing parents from a varied pool beat greedy choice. An archive reached 50.0% on SWE-bench against 23.0% (latest only) and 39.7% (greedy); Pareto selection gained 12.44% against 6.05% (always-best). No significance tests."
- Draft (35 words): "In two studies, drawing parents from a varied pool beat greedy choice: an archive reached 50.0% on SWE-bench against 23.0% (latest only) and 39.7% (greedy); Pareto selection gained 12.44% against 6.05% (always-best). No significance tests."
- Display name: "In two studies, drawing parents from a varied pool beat greedy choice" (slug kept; current "A varied parent pool beat keeping only the latest or best")
- Path: direct statement edit with History at the theme closeout.

## count-repeat-proposals-by-hash (technique; no direct record; evidence/count-repeat-proposals-by-hash.md)
- Conflict: its statement reads frequent repeats as the proposer being stuck; a matching hash is not semantic proof and repeats can have other causes.
- Current (17 words): "Hash each normalised proposal and count repeat proposals per generation; frequent repeats mean the proposer is stuck."
- Draft (26 words): "Hash each normalised proposal and count repeat proposals per generation; frequent repeats suggest the proposer may be stuck, though a hash match is not semantic proof."
- Display name: unchanged ("Hash normalised proposal text to count repeats")
- Path: direct statement edit with History at the theme closeout.

## coverage-gap-metric (technique; no direct record; evidence/coverage-gap-metric.md)
- Conflict: its statement reads a large gap as the best member missing what others found; improving-the-harness/3 treats the union as a clue, not proof one candidate can solve all.
- Current (29 words): "Track the coverage gap: tasks solved by any population member minus those solved by the best one. A large gap means the best member is missing what others found."
- Draft (38 words): "Track the coverage gap: tasks solved by any population member minus those solved by the best one. A large gap suggests the best member may be missing what others found, not that one candidate can solve them all."
- Display name: unchanged ("Coverage gap: tasks any member solves minus those the best solves")
- Path: direct statement edit with History at the theme closeout.

## optimizer-sees-recent-feedback (technique; no direct record; evidence/optimizer-sees-recent-feedback.md)
- Conflict: its momentum variant tells the optimizer that similar feedback means the changes are insufficient; repeated feedback can also reflect checker or context issues.
- Current (27 words): "Give the rewriting call its last N feedbacks; a momentum variant also shows past values and says that similar feedback across steps means the changes are insufficient."
- Draft (36 words): "Give the rewriting call its last N feedbacks; a momentum variant also shows past values and says similar feedback across steps may mean the changes are insufficient, though checker or context issues can also repeat it."
- Display name: "Show the optimizer its recent feedback; repeats may mean too-small changes" (slug kept; current "Show the optimizer its recent feedback, and read repeats as too-small changes")
- Path: direct statement edit with History at the theme closeout.

## weight-parents-by-descendants (technique; no direct record; evidence/weight-parents-by-descendants.md)
- Conflict: its statement prescribes weighting parents by lineage; improving-the-harness/3 requires no parent rule.
- Current (23 words): "Its own benchmark score weakly predicts how good its self-modified descendants will be. Weight parents by the pooled results of their lineage instead."
- Draft (30 words): "A candidate's own benchmark score weakly predicted how good its self-modified descendants would be; one design weights parents by their lineage's pooled results instead, an option rather than a rule."
- Display name: "Weighting a parent by its descendants' results is one option beside its own score" (slug kept; current "Weight a parent by its descendants' results, not its own score")
- Path: direct statement edit with History at the theme closeout.

## merge-variants-by-behaviour (technique; no direct record; evidence/merge-variants-by-behaviour.md)
- Conflict: its statement says merge gains were within seed noise and a gated merge did not beat no merge; merge effects were often comparable to seed variation, behaviour predicted merge acceptance, not deployment quality, and the gate did not reliably beat no merge.
- Current (34 words): "Behaviour on examples, such as where exactly one is right, predicts kept merges far better than prompt text. Merge gains were small, within seed noise, and a behaviour-gated merge did not beat no merge."
- Draft (34 words): "Behaviour on examples predicted kept merges far better than prompt text did, which is not deployment quality. Merge effects were small, often comparable to seed variation, and gated merges did not reliably beat none."
- Display name: "Behaviour predicted kept merges better than text; gated merges did not reliably beat none" (slug kept; current "Combine search variants by their behaviour, not their text")
- Path: direct statement edit with History at the theme closeout.

## record-variant-parent (technique; no direct record; evidence/record-variant-parent.md)
- Conflict: its statement says a score change traces to the change that made it; improving-the-harness/3 says a parent link alone does not establish what caused a gain.
- Current (31 words): "Store each variant's parent explicitly beside its score, so a score change traces to the change that made it and a champion that drifted through several neutral-looking accepted steps shows up."
- Draft (39 words): "Store each variant's parent explicitly beside its score, so a score change can be traced to the change between them and a champion that drifted through several neutral-looking accepted steps shows up; the link alone does not prove cause."
- Display name: unchanged ("Record each variant's parent")
- Path: direct statement edit with History at the theme closeout.

## skip-perfect-parents (technique; no direct record; evidence/skip-perfect-parents.md)
- Conflict: its statement treats a perfect minibatch score as nothing to learn; improving-the-harness/3 says a perfect score on a small sample does not settle cost, reliability or remaining needs.
- Current (28 words): "Before mutating a parent, check its score on the sampled minibatch; if it already scores perfect there, try no mutation, since the sample gives nothing to learn from."
- Draft (40 words): "Before mutating a parent, check its score on the sampled minibatch; one design skips mutation when it scores perfect there, as that sample gives no failure to learn from, though a perfect sample does not show all needs are met."
- Display name: "A parent perfect on the sample may be skipped for mutation" (slug kept; current "Spend no mutation on a parent already perfect on the sample")
- Path: direct statement edit with History at the theme closeout.

## one-change-per-variant (technique; no direct record; evidence/one-change-per-variant.md)
- Conflict: its statement says each variant's effect can be traced to one change; recording a one-field diff is not causal evidence, and improving-the-harness/3 does not take a parent link or recorded change as cause.
- Current (34 words): "In a self-improvement loop, describe the strategy as a fixed schema and let each proposal change one field, with lessons stripped of task IDs, so each variant's effect can be traced to one change."
- Draft (40 words): "In a self-improvement loop, describe the strategy as a fixed schema and let each proposal change one field, with lessons stripped of task IDs, so each variant differs by one recorded change; that diff is not causal evidence by itself."
- Display name: unchanged ("Change one field of a fixed schema per proposal")
- Path: direct statement edit with History at the theme closeout.

## reward-against-same-generation-random (technique; no direct record; evidence/reward-against-same-generation-random.md)
- Conflict: its statement says the normalization removes drift; it adjusts against a contemporaneous baseline and cannot guarantee drift is removed.
- Current (26 words): "Z-score each guided action's reward against the same generation's random slots, which removes drift, and keep 40-60% of slots random every generation as an exploration floor."
- Draft (34 words): "Z-score each guided action's reward against the same generation's random slots, adjusting against a contemporaneous baseline rather than guaranteeing drift is removed, and keep 40-60% of slots random every generation as an exploration floor."
- Display name: unchanged ("Score guided actions against the same generation's random slots")
- Path: direct statement edit with History at the theme closeout.

## proposer-inputs-as-files-with-history (technique; no direct record; evidence/proposer-inputs-as-files-with-history.md)
- Conflict: its statement says a missing output falls back to the parent so acceptance rejects it; noise can rescore a no-op differently, so the fallback is recorded honestly as a no-op.
- Current (39 words): "Give an agent proposer the parent and its feedback as files, not in the prompt, plus a history rebuilt each iteration from every prior plan and score; a missing output falls back to the parent, so acceptance rejects it."
- Draft (39 words): "Give an agent proposer the parent and its feedback as files, plus a history rebuilt each iteration from prior plans and scores; a missing output falls back to the parent, recorded as a no-op since noise can rescore it."
- Display name: unchanged ("Give a coding-agent proposer its inputs as files plus a rebuilt history")
- Path: direct statement edit with History at the theme closeout.

## Checked and left unchanged (bounded observations or optional techniques)
- Findings stated with their settings and limits: parent-inheritance-beat-seed-reset, population-evidence-beat-parent-only, population-evidence-fewer-tokens, population-solves-more-than-best, population-block-shifted-proposals, wider-evidence-not-extra-step, comparative-diagnosis-beat-single-failure, lineage-weighted-search-beat-dgm, dgm-best-agent-did-not-beat-start, resampling-matches-evolution (second-hand, stated), pareto-selection-little-difference, diverse-sample-helped-only-seed-reset, factor-guided-search-results, summaries-of-past-programs-stall (not shown for coding agents), evolved-prompts-beat-baselines-unmatched, hypermutation-highest-operator-yield (one benchmark), mutator-ignored-fitness-numbers, meta-optimized-proposer-mixed, demo-choice-and-tip-most-important, weighted-parents-and-bandit-beat-greedy (one search), multi-task-search-beat-single-task-reruns (selection stated), mfea-transfer-often-sped-convergence (not prompts or programs), behaviour-gated-merge-no-better, hill-climbed-skill-beat-gepa-claim (unverified claims), proposer-read-82-files.
- Techniques describing one implementation, optional under the decision, with their constants as examples: the remaining 50 of the bundle's 60 techniques (parent samplers, bandits, archives and niches, ledgers and cards, merges, screens, repair, replay and the proposer-context designs).
- Inventory: 94 items = 8 ideas (all drafted), 26 findings (1 drafted, 25 unchanged above), 60 techniques (10 drafted, 50 unchanged).
- Incoming: evaluate-some-of-what-the-filter-skips and many-comparisons-inflate-the-best relate to search-from-an-archive in terms that stay true of an optional archive; unchanged.

## Summary table
| Slug | Kind | Record | Current words | Draft words | Display name after |
|---|---|---|---|---|---|
| build-on-the-surviving-parent | idea | signed (agreed 2026-11-16) | 32 | 38 | Under a small budget, building on the best so far can beat restarting |
| search-from-an-archive | idea | signed (agreed 2026-11-16) | 40 | 37 | A search may draw parents from an archive of varied variants |
| evolve-the-mutation-instructions | idea | signed (agreed 2026-11-17) | 36 | 39 | Mutation instructions can evolve along with the candidates |
| mutation-reads-the-population | idea | signed (agreed 2026-11-16) | 37 | 39 | The mutation step can read evidence from the wider population |
| search-memory-as-tested-factors | idea | signed (agreed 2026-11-16) | 40 | 36 | Search memory may hold summaries, lessons, hypotheses or factors, with claimed effects evidenced |
| size-search-budget-in-proposals | idea | no direct record | 37 | 36 | Size a search budget by the exploration it buys, and record how much happened |
| optimize-related-tasks-together | idea | no direct record | 37 | 36 | unchanged |
| pick-proposer-model-by-gain | idea | no direct record | 39 | 35 | A bandit over past gains is one way to pick each proposal's model |
| archive-beats-greedy-search | evidence | no direct record | 32 | 35 | In two studies, drawing parents from a varied pool beat greedy choice |
| count-repeat-proposals-by-hash | technique | no direct record | 17 | 26 | unchanged |
| coverage-gap-metric | technique | no direct record | 29 | 38 | unchanged |
| optimizer-sees-recent-feedback | technique | no direct record | 27 | 36 | Show the optimizer its recent feedback; repeats may mean too-small changes |
| weight-parents-by-descendants | technique | no direct record | 23 | 30 | Weighting a parent by its descendants' results is one option beside its own score |
| merge-variants-by-behaviour | technique | no direct record | 34 | 34 | Behaviour predicted kept merges better than text; gated merges did not reliably beat none |
| record-variant-parent | technique | no direct record | 31 | 39 | unchanged |
| skip-perfect-parents | technique | no direct record | 28 | 40 | A parent perfect on the sample may be skipped for mutation |
| one-change-per-variant | technique | no direct record | 34 | 40 | unchanged |
| reward-against-same-generation-random | technique | no direct record | 26 | 34 | unchanged |
| proposer-inputs-as-files-with-history | technique | no direct record | 39 | 39 | unchanged |

## Decision text and bundle impacts at the closeout
- Item-based: decision:agent-memory/7 holds induce-routines-from-successes and decision:harness-engineering/3 holds seed-the-loop-with-a-draft, each with a queued relation reason. agent-memory/7 is already queued for a citation-only refresh by improving-the-harness/1; that one refresh at the closeout covers both changes (no second entry). harness-engineering/3 is a new refresh. No other agreed bundle holds a changed item; one-change-per-variant, reward-against-same-generation-random and proposer-inputs-as-files-with-history are in none (evaluation/7's recorded bundle does not hold one-change-per-variant). Cumulative refreshes after /3: five (evaluation/8, agent-memory/7, verification/6, evaluation/1, harness-engineering/3).
- Text: the title change updated one citation in improving-the-harness/4, which is pending and unrecorded, so no refresh. improving-the-harness/3 itself is recorded at the closeout.
- Overlap with the improving-the-harness/1 and /2 queues: none of these items or fields; those queues stay exactly as accepted.
- Earlier queues naming these items: build-on-the-surviving-parent in review/harness-engineering-closeout-metadata-2026-11-26.json; search-from-an-archive in review/verification-7-idea-rewordings-2026-11-26.md; seed-the-loop-with-a-draft in review/harness-engineering-3-idea-rewordings-2026-11-26.md; seed-the-loop-with-a-draft in review/harness-engineering-closeout-metadata-2026-11-26.json. Each was applied at its own theme closeout; every before value here is the current post-closeout text, so nothing conflicts.

## JSON (drafts)
```json
[
 {
  "slug": "build-on-the-surviving-parent",
  "draft": "Building on the best candidate so far, rather than rewriting the original each round, can preserve useful work under a small budget; inheriting the parent mattered more than richer failure feedback in one study. Other parents remain valid.",
  "display_name": "Under a small budget, building on the best so far can beat restarting"
 },
 {
  "slug": "search-from-an-archive",
  "draft": "When an agent searches over its own harness or prompts, keeping varied variants and sometimes drawing parents from them can aid exploration; it is optional, and an archive-specific benefit needs evidence that varies or removes the archive.",
  "display_name": "A search may draw parents from an archive of varied variants"
 },
 {
  "slug": "evolve-the-mutation-instructions",
  "draft": "Applied to the proposal step: the instructions that produce mutations can evolve with the candidates; in one study a fixed mutation prompt's gains flattened, the authors' account; that study used thousands of cheap evaluations, a scale, not a threshold.",
  "display_name": "Mutation instructions can evolve along with the candidates"
 },
 {
  "slug": "mutation-reads-the-population",
  "draft": "Applied to the proposal step: the proposer can read outcomes from other evaluated variants, including those never eligible as parents, not only the chosen parent, selected or summarized as the next proposal needs. Parent selection stays as it was.",
  "display_name": "The mutation step can read evidence from the wider population"
 },
 {
  "slug": "search-memory-as-tested-factors",
  "draft": "A search's memory of past candidates can hold summaries, lessons, hypotheses or named factors. Support a claimed effect with appropriate evidence, existing or new, without inferring cause from score correlation; ablation is one way to investigate.",
  "display_name": "Search memory may hold summaries, lessons, hypotheses or factors, with claimed effects evidenced"
 },
 {
  "slug": "size-search-budget-in-proposals",
  "draft": "Set a search's budget for the likely value of its exploration, with no fixed proposal count or selection-set multiple. One proposal may be adequate but does not establish a broad search, so report how much happened.",
  "display_name": "Size a search budget by the exploration it buys, and record how much happened"
 },
 {
  "slug": "optimize-related-tasks-together",
  "draft": "When optimizing a prompt or program for many related tasks, one search over all of them can carry what it learns between tasks; check transfer and regressions, since evidence that it matches dedicated runs is selective.",
  "display_name": null
 },
 {
  "slug": "pick-proposer-model-by-gain",
  "draft": "When a search can call several proposer models, a bandit rewarded by past improvements, optionally blended with cost, is one way to choose each proposal's model; win rate alone can reflect easier opportunities or noise.",
  "display_name": "A bandit over past gains is one way to pick each proposal's model"
 },
 {
  "slug": "archive-beats-greedy-search",
  "draft": "In two studies, drawing parents from a varied pool beat greedy choice: an archive reached 50.0% on SWE-bench against 23.0% (latest only) and 39.7% (greedy); Pareto selection gained 12.44% against 6.05% (always-best). No significance tests.",
  "display_name": "In two studies, drawing parents from a varied pool beat greedy choice"
 },
 {
  "slug": "count-repeat-proposals-by-hash",
  "draft": "Hash each normalised proposal and count repeat proposals per generation; frequent repeats suggest the proposer may be stuck, though a hash match is not semantic proof.",
  "display_name": null
 },
 {
  "slug": "coverage-gap-metric",
  "draft": "Track the coverage gap: tasks solved by any population member minus those solved by the best one. A large gap suggests the best member may be missing what others found, not that one candidate can solve them all.",
  "display_name": null
 },
 {
  "slug": "optimizer-sees-recent-feedback",
  "draft": "Give the rewriting call its last N feedbacks; a momentum variant also shows past values and says similar feedback across steps may mean the changes are insufficient, though checker or context issues can also repeat it.",
  "display_name": "Show the optimizer its recent feedback; repeats may mean too-small changes"
 },
 {
  "slug": "weight-parents-by-descendants",
  "draft": "A candidate's own benchmark score weakly predicted how good its self-modified descendants would be; one design weights parents by their lineage's pooled results instead, an option rather than a rule.",
  "display_name": "Weighting a parent by its descendants' results is one option beside its own score"
 },
 {
  "slug": "merge-variants-by-behaviour",
  "draft": "Behaviour on examples predicted kept merges far better than prompt text did, which is not deployment quality. Merge effects were small, often comparable to seed variation, and gated merges did not reliably beat none.",
  "display_name": "Behaviour predicted kept merges better than text; gated merges did not reliably beat none"
 },
 {
  "slug": "record-variant-parent",
  "draft": "Store each variant's parent explicitly beside its score, so a score change can be traced to the change between them and a champion that drifted through several neutral-looking accepted steps shows up; the link alone does not prove cause.",
  "display_name": null
 },
 {
  "slug": "skip-perfect-parents",
  "draft": "Before mutating a parent, check its score on the sampled minibatch; one design skips mutation when it scores perfect there, as that sample gives no failure to learn from, though a perfect sample does not show all needs are met.",
  "display_name": "A parent perfect on the sample may be skipped for mutation"
 },
 {
  "slug": "one-change-per-variant",
  "draft": "In a self-improvement loop, describe the strategy as a fixed schema and let each proposal change one field, with lessons stripped of task IDs, so each variant differs by one recorded change; that diff is not causal evidence by itself.",
  "display_name": null
 },
 {
  "slug": "reward-against-same-generation-random",
  "draft": "Z-score each guided action's reward against the same generation's random slots, adjusting against a contemporaneous baseline rather than guaranteeing drift is removed, and keep 40-60% of slots random every generation as an exploration floor.",
  "display_name": null
 },
 {
  "slug": "proposer-inputs-as-files-with-history",
  "draft": "Give an agent proposer the parent and its feedback as files, plus a history rebuilt each iteration from prior plans and scores; a missing output falls back to the parent, recorded as a no-op since noise can rescore it.",
  "display_name": null
 }
]
```

## Closeout queue (reviewer-accepted 2026-11-27 at 3fbe2761; review/codex-review/improving-the-harness-3-audit-2026-11-27.md)
- Accepted as unapplied candidates for the improving-the-harness theme closeout only: the 19 drafts above, with their display names, and the 11 typed metadata entries in review/improving-the-harness-3-metadata-2026-11-27.json.
- Signed, via ./sb propose and owner acceptance (5): build-on-the-surviving-parent, search-from-an-archive, evolve-the-mutation-instructions, mutation-reads-the-population, search-memory-as-tested-factors. Direct edits with History (14): size-search-budget-in-proposals, optimize-related-tasks-together, pick-proposer-model-by-gain, archive-beats-greedy-search, count-repeat-proposals-by-hash, coverage-gap-metric, optimizer-sees-recent-feedback, weight-parents-by-descendants, merge-variants-by-behaviour, record-variant-parent, skip-perfect-parents, one-change-per-variant, reward-against-same-generation-random, proposer-inputs-as-files-with-history.
- Bundle refreshes: harness-engineering/3 (new); agent-memory/7 already queued by improving-the-harness/1 and covering this change too. The /1 and /2 queues are unchanged. Cumulative improving-the-harness queue: 40 drafts (7 signed), 26 metadata fields, one historical Notes replacement, five refreshes (evaluation/8, agent-memory/7, verification/6, evaluation/1, harness-engineering/3).
