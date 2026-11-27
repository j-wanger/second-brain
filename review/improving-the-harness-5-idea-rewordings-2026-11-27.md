# improving-the-harness/5: governing-idea rewordings and metadata inventory (2026-11-27)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-27-walkthrough-improving-the-harness-5-acceptance.md (owner answer "Agreed"). Targets are the active items in Coverage().items. Currently signed items go through ./sb propose and owner acceptance at the improving-the-harness theme closeout; gate-consolidation-on-replayed-tasks is not currently signed (its 2026-11-18 agreement matches the dropped concepts/ archive, not the active evidence/ technique) and is a direct edit with History, both preserved; the READ-recorded select-changes-with-the-deployed-agent is a direct edit with History, its READ record preserved exactly, with no proposal; unsigned ones are direct statement edits with History. Signed and READ records, all live decision bundles, the agreement cache and the improving-the-harness/1 to /4 queues are unchanged. Metadata fields are in review/improving-the-harness-5-metadata-2026-11-27.json only.

## select-changes-with-the-deployed-agent (idea; READ record (2026-11-16), preserved; concepts/select-changes-with-the-deployed-agent.md)
- Conflict: its statement confirms changes only by the deployed agent's own runs, never a stronger model, replay or judge; improving-the-harness/5 checks the intended configuration and lets other models, simulations, saved outputs and judges help where valid, without assuming they predict the changed agent.
- Current (38 words): "A change's value, such as a repair or prompt edit, belongs to the agent that will run it: model, prompt, history handling and decoding. Confirm changes by that agent's own runs, not a stronger model, replay or judge."
- Draft (40 words): "A change's value, such as a repair or prompt edit, belongs to the configuration that will run it: model, prompt, tools, history handling and decoding. Check it on that configuration where needed; other models, replays or judges help where valid."
- Display name: "Check a change on the configuration that will run it" (slug kept; current "Pick a change by how the deployed agent does with it")
- Path: direct statement edit with History at the theme closeout; READ record unchanged, no proposal.

## search-on-denser-proxy (idea; signed (agreed 2026-11-16); concepts/search-on-denser-proxy.md)
- Conflict: its statement scores the strict metric only at the end; improving-the-harness/5 lets a dense proxy justify further investigation, while acceptance checks the final requirements.
- Current (26 words): "When the strict metric is too sparse to reward small changes, optimise a denser one during search and score the strict one only at the end."
- Draft (33 words): "When the strict metric is too sparse to reward small changes, a denser valid proxy can guide search; check the strict requirements before acceptance, since a proxy gain alone does not meet them."
- Display name: "A denser proxy can guide search; acceptance checks the strict requirements" (slug kept; current "Search on a denser proxy, promote on the strict metric")
- Path: ./sb propose and owner acceptance at the theme closeout.

## regularize-search-moves (idea; signed (agreed 2026-11-16); concepts/regularize-search-moves.md)
- Conflict: its statement prescribes few edits and no gain accepted inside noise; improving-the-harness/5 makes no statistical gate compulsory, sets tolerances from requirements and consequences, and keeps narrow fixes acceptable.
- Current (38 words): "A harness search can climb its evolve set while out-of-distribution gains shrink. Keep the edit space open but regulate how the search moves: few edits per candidate, no gain accepted inside run-to-run noise, no added cost without gain."
- Draft (35 words): "A harness search can climb its evolve set while out-of-distribution gains shrink. Regulating how it moves can help, such as limiting edits, treating gains within run-to-run noise as unestablished and not adding cost without benefit."
- Display name: "Regulating how a harness search moves can limit overfitting" (slug kept; current "Regularize how a harness search moves, not what it may edit")
- Path: ./sb propose and owner acceptance at the theme closeout.

## promote-loosely-select-at-the-end (idea; signed (agreed 2026-11-18); concepts/promote-loosely-select-at-the-end.md)
- Conflict: its statement applies the deployment preference once at the end; improving-the-harness/5 keeps exploration apart from final acceptance without fixing when a preference applies, and requirements and budgets still bind.
- Current (40 words): "Applied to a search with several goals, such as quality and cost: promote a candidate that improves any goal within tolerance, and apply the deployment preference at the end or past a quality floor. Applied throughout, it rejects stepping stones."
- Draft (39 words): "Applied to a search with several goals, such as quality and cost: a candidate improving one goal within tolerance may be kept for exploration, while final requirements apply at acceptance; a strict final rule throughout can reject stepping stones."
- Display name: "Keep stepping stones in search; apply final requirements at acceptance" (slug kept; current "Apply the deployment rule once, at the end of the search")
- Path: ./sb propose and owner acceptance at the theme closeout.

## rescore-earlier-tasks-after-evolving (idea; signed (agreed 2026-11-16); concepts/rescore-earlier-tasks-after-evolving.md)
- Conflict: its statement re-scores every earlier task set after each stage; improving-the-harness/5 chooses coverage and frequency by reach and consequences rather than rerunning every historical set after every step.
- Current (35 words): "Applied to an agent improved over a sequence of task types: re-score every earlier task set after each later stage. Evolving on a new task can erase earlier gains, most when the task types differ."
- Draft (38 words): "Applied to an agent improved over a sequence of task types: check relevant earlier capabilities after later stages, by reach and consequences. In one study, evolving on a new task erased earlier gains, most when task types differed."
- Display name: "Recheck earlier capabilities after later rounds of self-improvement" (slug kept; current "Re-score earlier task sets after each later round of self-improvement")
- Path: ./sb propose and owner acceptance at the theme closeout.

## flat-curve-is-not-convergence (idea; no direct record; concepts/flat-curve-is-not-convergence.md)
- Conflict: its statement prescribes a fixed denominator and diagnosis before widening; improving-the-harness/5 tracks repairs, relapses and regressions where useful and keeps stopping for cost or lack of useful progress valid.
- Current (35 words): "A flat score curve in a self-improvement loop does not show convergence. Fix the early failures as a denominator, track repairs, relapses and new regressions, and diagnose which stage stalled before widening the search space."
- Draft (32 words): "A flat score curve in a self-improvement loop does not show convergence. Tracking repairs, relapses and new regressions can diagnose a stall; stopping for cost or lack of useful progress remains valid."
- Display name: unchanged ("A flat score curve in self-improvement is not convergence")
- Path: direct statement edit with History at the theme closeout.

## evaluate-some-of-what-the-filter-skips (idea; no direct record; concepts/evaluate-some-of-what-the-filter-skips.md)
- Conflict: its statement prescribes a fixed random share of skipped candidates; improving-the-harness/5 assesses relevant misses by permitted sampling, audits or other adequate evidence, with no fixed share or execution of unsafe rejected candidates.
- Current (38 words): "A filter that decides which candidates get a full evaluation never sees the outcomes of those it skips, so its mistakes stay invisible and cannot teach it. Fully evaluate a fixed random share of skipped candidates, labelled separately."
- Draft (39 words): "A filter that decides which candidates get a full evaluation never sees the outcomes of those it skips, so its mistakes stay hidden. Assess relevant misses by permitted sampling, audits or other adequate evidence, and report unexamined outcomes honestly."
- Display name: "Check what a filter skips with permitted sampling or audits" (slug kept; current "Evaluate a random share of what a filter skips")
- Path: direct statement edit with History at the theme closeout.

## explore-skipped-at-fixed-rate (technique; no direct record; evidence/explore-skipped-at-fixed-rate.md)
- Conflict: its statement evaluates every discarded candidate with a fixed probability; improving-the-harness/5 implies no fixed random share and no execution of unsafe rejected candidates.
- Current (32 words): "Every candidate a filter discards or stops early is fully evaluated anyway with a fixed probability (default 0.3), and those outcomes are marked as explored so they can feed the filter's lessons."
- Draft (35 words): "One allocator fully evaluates a candidate its filter discards or stops early with a fixed probability (default 0.3), marked as explored to feed the filter's lessons; only candidates safe and permitted to run are eligible."
- Display name: "One allocator fully evaluates some skipped candidates at a fixed probability, where safe" (slug kept; current "Fully evaluate skipped candidates at a fixed probability")
- Path: direct statement edit with History at the theme closeout.

## paired-replay-every-pair-wins (technique; no direct record; evidence/paired-replay-every-pair-wins.md)
- Conflict: its statement adopts only if every pair wins; improving-the-harness/5 says no requirement that every pair win applies to every change.
- Current (37 words): "Replay baseline and candidate from the same pinned commit, task, model route and check commands, alternating arm order; adopt only if every pair (2 to 5, default 2) wins, and stop once one pair shows no gain."
- Draft (39 words): "One tool replays baseline and candidate under the same pinned commit, task, model and checks, alternating arm order, and adopts only if every pair (2 to 5, default 2) wins; that rule is its choice, not a general requirement."
- Display name: "One tool replays baseline and candidate from one pinned commit and requires every pair to win" (slug kept; current "Replay baseline and candidate from one pinned commit; every pair must win")
- Path: direct statement edit with History at the theme closeout.

## minimum-edit-size-rule (technique; no direct record; evidence/minimum-edit-size-rule.md)
- Conflict: its statement rules out single-task edits because their aggregate gain sits below noise; improving-the-harness/5 lets a demonstrated defect and its corrected behaviour justify a narrow fix.
- Current (30 words): "Each candidate declares the failure clusters it targets, covering at least 2 tasks or 0.06 headroom, since a single-task edit's ceiling of 1/n_tasks sits below run-to-run noise; records are append-only."
- Draft (38 words): "One loop makes each candidate declare the failure clusters it targets, covering at least 2 tasks or 0.06 headroom, holding that a single-task edit's aggregate gain sits below run-to-run noise; a narrow fix can still be checked directly."
- Display name: "One loop requires each candidate to target several tasks or enough headroom" (slug kept; current "Each candidate must target enough tasks to be readable")
- Path: direct statement edit with History at the theme closeout.

## gate-consolidation-on-replayed-tasks (technique; not currently signed: direct record reworded, text not matching, not applying (the 2026-11-18 agreement matches the dropped concepts/ archive), preserved; evidence/gate-consolidation-on-replayed-tasks.md)
- Conflict: its statement makes replaying held-out tasks and staging only changes that score better the rule; improving-the-harness/5 lets a demonstrated defect and its corrected behaviour justify a narrow fix and makes no one check universal.
- Current (29 words): "An offline pass that rewrites memory or skills does not show the rewrite helps. Replay held-out tasks under old and new text and stage only changes that score better."
- Draft (39 words): "An offline pass that rewrites memory or skills does not by itself show the rewrite helps. Replaying relevant tasks under old and new text is one way to check it before staging; a concrete fix can be checked directly."
- Display name: "Check offline consolidation before staging it, for example on replayed tasks" (slug kept; current "Gate offline consolidation on replayed tasks")
- Path: direct statement edit with History at the theme closeout; the old agreement and the dropped archive are preserved, no proposal and no new agreement.

## judge-harness-changes-on-weaker-models (technique; no direct record; evidence/judge-harness-changes-on-weaker-models.md)
- Conflict: its statement makes judging on weaker models a general rule from a model-strength claim; improving-the-harness/5 checks the intended configuration and the claim, and the weaker-model check is settled specifically for instruction cuts.
- Current (28 words): "Judge a tool or harness change on the weaker ones too. A frontier model absorbs sloppy tools and shows parity, while a weaker one shows the change's effect."
- Draft (40 words): "Where the claim covers several models, check a tool or harness change on weaker ones too: a frontier model can absorb sloppy tools and show parity where a weaker one shows an effect. Instruction cuts keep their own agreed check."
- Display name: "Where a claim spans models, check a harness change on weaker ones too" (slug kept; current "Judge a harness change on weaker models too")
- Path: direct statement edit with History at the theme closeout.

## proposer-new-mechanisms-no-delegation (technique; no direct record; evidence/proposer-new-mechanisms-no-delegation.md)
- Conflict: its statement says parameter-only variants almost always regress or tie as fact; the claim is the source's own, unmeasured.
- Current (37 words): "Tell an agent proposer to build new mechanisms rather than parameter-only variants, which almost always regress or tie, to work in its main session since constraints get lost when delegated, and to report on each past iteration."
- Draft (40 words): "One loop tells an agent proposer to build new mechanisms rather than parameter-only variants, which it reports mostly regressed or tied (unmeasured), to work in its main session so constraints are not lost in delegation, and to report past iterations."
- Display name: "One loop's proposer builds new mechanisms and does not delegate" (slug kept; current "An agent proposer builds new mechanisms and does not delegate")
- Path: direct statement edit with History at the theme closeout.

## trial-metric-passively-first (technique; no direct record; evidence/trial-metric-passively-first.md)
- Conflict: its statement promotes a metric on variation and correlation alone; correlation does not validate a metric as a target, and what may enter the objective is improving-the-harness/6's pending question.
- Current (28 words): "Before making a cheap metric a search target, compute it passively on existing runs; promote it only if it varies between candidates and correlates with the main score."
- Draft (26 words): "A proposed check: measure a cheap metric on existing runs for variation and alignment with the intended outcome; correlation alone does not validate it for optimization."
- Display name: "A proposed check for a cheap optimization metric" (slug kept; current "Run a cheap metric passively before optimising it")
- Path: direct statement edit with History at the theme closeout.

## shadow-challenger-on-disagreements (technique; no direct record; evidence/shadow-challenger-on-disagreements.md)
- Conflict: its statement executes the union of both sides' requested evaluations unconditionally; improving-the-harness/5 implies no execution of unsafe rejected candidates.
- Current (31 words): "Run a challenger policy in shadow beside the incumbent; count only candidates where the two disagree, and execute the union of both sides' requested evaluations so neither side's outcomes are censored."
- Draft (39 words): "Run a challenger policy in shadow beside the incumbent; count only candidates where the two disagree, and run the union of both sides' requested evaluations so neither side's outcomes are censored, only where each evaluation is safe and permitted."
- Display name: "Compare a shadow challenger policy where it disagrees with the incumbent" (slug kept; current "Judge a challenger policy only where it disagrees with the incumbent")
- Path: direct statement edit with History at the theme closeout.

## Checked and left unchanged
- gates-erode-redundant-safeguards (signed): its statement is already conditional (a loop can delete a safeguard unseen) and matches the approved policy; unchanged.
- The statistical-gate techniques (adopt-change-only-where-baseline-fails, bayesian-accept-with-canary-tasks, cost-aware-admissibility, median-of-three-rollouts-gate, paired-se-gate-on-validation, pre-registered-interval-promotion-gate, refuse-promotion-without-noise-estimate, simplest-arm-within-noise-band, graded-plateau-signal-with-noise-bar, cost-breaks-ties-only, next-batch-and-family-guards): each describes one implementation's gate; optional under the decision, which makes no one gate compulsory.
- Findings stated with their settings and limits, including the transfer findings under select-changes-with-the-deployed-agent (model-specific effects, executor disagreement, replay losses), the safeguard-erosion findings, the gate sweeps and the regularized-search results; unchanged.
- Inventory: 149 bundle items = 8 ideas (7 drafted), 89 findings (0 drafted), 52 techniques (8 drafted). The 47 preread items were read in full and the other 102 checked by statement for contradictions with the approved policy; the reviewer's later reading of all 102 remaining statements and six further full items added five drafts (gate-consolidation-on-replayed-tasks, judge-harness-changes-on-weaker-models, proposer-new-mechanisms-no-delegation, trial-metric-passively-first, shadow-challenger-on-disagreements), and minimum-edit-size-rule's draft keeps its one-task rationale as the source's, not proof a narrow fix is unjustified.

## Summary table
| Slug | Kind | Record | Current words | Draft words | Display name after |
|---|---|---|---|---|---|
| select-changes-with-the-deployed-agent | idea | READ record (2026-11-16), preserved | 38 | 40 | Check a change on the configuration that will run it |
| search-on-denser-proxy | idea | signed (agreed 2026-11-16) | 26 | 33 | A denser proxy can guide search; acceptance checks the strict requirements |
| regularize-search-moves | idea | signed (agreed 2026-11-16) | 38 | 35 | Regulating how a harness search moves can limit overfitting |
| promote-loosely-select-at-the-end | idea | signed (agreed 2026-11-18) | 40 | 39 | Keep stepping stones in search; apply final requirements at acceptance |
| rescore-earlier-tasks-after-evolving | idea | signed (agreed 2026-11-16) | 35 | 38 | Recheck earlier capabilities after later rounds of self-improvement |
| flat-curve-is-not-convergence | idea | no direct record | 35 | 32 | unchanged |
| evaluate-some-of-what-the-filter-skips | idea | no direct record | 38 | 39 | Check what a filter skips with permitted sampling or audits |
| explore-skipped-at-fixed-rate | technique | no direct record | 32 | 35 | One allocator fully evaluates some skipped candidates at a fixed probability, where safe |
| paired-replay-every-pair-wins | technique | no direct record | 37 | 39 | One tool replays baseline and candidate from one pinned commit and requires every pair to win |
| minimum-edit-size-rule | technique | no direct record | 30 | 38 | One loop requires each candidate to target several tasks or enough headroom |
| gate-consolidation-on-replayed-tasks | technique | not currently signed: direct record reworded, text not matching, not applying (the 2026-11-18 agreement matches the dropped concepts/ archive), preserved | 29 | 39 | Check offline consolidation before staging it, for example on replayed tasks |
| judge-harness-changes-on-weaker-models | technique | no direct record | 28 | 40 | Where a claim spans models, check a harness change on weaker ones too |
| proposer-new-mechanisms-no-delegation | technique | no direct record | 37 | 40 | One loop's proposer builds new mechanisms and does not delegate |
| trial-metric-passively-first | technique | no direct record | 28 | 26 | A proposed check for a cheap optimization metric |
| shadow-challenger-on-disagreements | technique | no direct record | 31 | 39 | Compare a shadow challenger policy where it disagrees with the incumbent |

## Decision text and bundle impacts at the closeout
- Item-based: decision:agent-memory/7 holds induce-routines-from-successes; agent-memory/7 is already queued for refresh by improving-the-harness/1 (also covering /3), so no second entry.
- Citation-only text refreshes (policies unchanged): the title change updated citations in context-engineering/2, /3 and /9, verification/7 and map/3 (new refreshes) and agent-memory/7 (already queued by improving-the-harness/1; that one refresh covers this change too).
- Overlap with the improving-the-harness/1 to /4 queues: evaluate-some-of-what-the-filter-skips, flat-curve-is-not-convergence, induce-routines-from-successes, regularize-search-moves. The /3 queue already holds size-search-budget-in-proposals's relation to flat-curve-is-not-convergence (owned by size-search-budget, unchanged here), and the /4 queue leaves regularize-search-moves's relation to optimizer-prompts-omit-measurement unchanged; induce-routines-from-successes also appears in the /3 queue, for its different relation to search-memory-as-tested-factors; this queue adds only its relation to select-changes-with-the-deployed-agent, /3's bytes and before-values stay as accepted, and agent-memory/7's single refresh covers both. No field here duplicates a prior field, and those queues stay exactly as accepted.
- Earlier queues naming these items: search-on-denser-proxy in review/evaluation-6-metadata-2026-11-27.json; select-changes-with-the-deployed-agent in review/evaluation-4-metadata-2026-11-27.json; select-changes-with-the-deployed-agent in review/harness-engineering-closeout-metadata-2026-11-26.json; select-changes-with-the-deployed-agent in review/verification-4-idea-rewordings-2026-11-26.md; select-changes-with-the-deployed-agent in review/verification-4-metadata-2026-11-26.json; stage-harness-change-live in review/evaluation-7-idea-rewordings-2026-11-27.md; stage-harness-change-live in review/evaluation-7-metadata-2026-11-27.json. Each was applied at its own theme closeout; every before value here is the current post-closeout text, so nothing conflicts.
- Cumulative improving-the-harness queue after /5: 61 drafts (11 signed; /5: 4 signed, 11 direct), 38 metadata fields, one historical Notes replacement, ten refreshes: two item-based (evaluation/8, harness-engineering/3) and eight whole-bundle text refreshes for title citations (agent-memory/7, verification/6, evaluation/1, context-engineering/2, context-engineering/3, context-engineering/9, verification/7, map/3); agent-memory/7 has both citation changes and queued item changes (induce-routines-from-successes, from /3 and /5), covered by its one refresh.

## JSON (drafts)
```json
[
 {
  "slug": "select-changes-with-the-deployed-agent",
  "draft": "A change's value, such as a repair or prompt edit, belongs to the configuration that will run it: model, prompt, tools, history handling and decoding. Check it on that configuration where needed; other models, replays or judges help where valid.",
  "display_name": "Check a change on the configuration that will run it"
 },
 {
  "slug": "search-on-denser-proxy",
  "draft": "When the strict metric is too sparse to reward small changes, a denser valid proxy can guide search; check the strict requirements before acceptance, since a proxy gain alone does not meet them.",
  "display_name": "A denser proxy can guide search; acceptance checks the strict requirements"
 },
 {
  "slug": "regularize-search-moves",
  "draft": "A harness search can climb its evolve set while out-of-distribution gains shrink. Regulating how it moves can help, such as limiting edits, treating gains within run-to-run noise as unestablished and not adding cost without benefit.",
  "display_name": "Regulating how a harness search moves can limit overfitting"
 },
 {
  "slug": "promote-loosely-select-at-the-end",
  "draft": "Applied to a search with several goals, such as quality and cost: a candidate improving one goal within tolerance may be kept for exploration, while final requirements apply at acceptance; a strict final rule throughout can reject stepping stones.",
  "display_name": "Keep stepping stones in search; apply final requirements at acceptance"
 },
 {
  "slug": "rescore-earlier-tasks-after-evolving",
  "draft": "Applied to an agent improved over a sequence of task types: check relevant earlier capabilities after later stages, by reach and consequences. In one study, evolving on a new task erased earlier gains, most when task types differed.",
  "display_name": "Recheck earlier capabilities after later rounds of self-improvement"
 },
 {
  "slug": "flat-curve-is-not-convergence",
  "draft": "A flat score curve in a self-improvement loop does not show convergence. Tracking repairs, relapses and new regressions can diagnose a stall; stopping for cost or lack of useful progress remains valid.",
  "display_name": null
 },
 {
  "slug": "evaluate-some-of-what-the-filter-skips",
  "draft": "A filter that decides which candidates get a full evaluation never sees the outcomes of those it skips, so its mistakes stay hidden. Assess relevant misses by permitted sampling, audits or other adequate evidence, and report unexamined outcomes honestly.",
  "display_name": "Check what a filter skips with permitted sampling or audits"
 },
 {
  "slug": "explore-skipped-at-fixed-rate",
  "draft": "One allocator fully evaluates a candidate its filter discards or stops early with a fixed probability (default 0.3), marked as explored to feed the filter's lessons; only candidates safe and permitted to run are eligible.",
  "display_name": "One allocator fully evaluates some skipped candidates at a fixed probability, where safe"
 },
 {
  "slug": "paired-replay-every-pair-wins",
  "draft": "One tool replays baseline and candidate under the same pinned commit, task, model and checks, alternating arm order, and adopts only if every pair (2 to 5, default 2) wins; that rule is its choice, not a general requirement.",
  "display_name": "One tool replays baseline and candidate from one pinned commit and requires every pair to win"
 },
 {
  "slug": "minimum-edit-size-rule",
  "draft": "One loop makes each candidate declare the failure clusters it targets, covering at least 2 tasks or 0.06 headroom, holding that a single-task edit's aggregate gain sits below run-to-run noise; a narrow fix can still be checked directly.",
  "display_name": "One loop requires each candidate to target several tasks or enough headroom"
 },
 {
  "slug": "gate-consolidation-on-replayed-tasks",
  "draft": "An offline pass that rewrites memory or skills does not by itself show the rewrite helps. Replaying relevant tasks under old and new text is one way to check it before staging; a concrete fix can be checked directly.",
  "display_name": "Check offline consolidation before staging it, for example on replayed tasks"
 },
 {
  "slug": "judge-harness-changes-on-weaker-models",
  "draft": "Where the claim covers several models, check a tool or harness change on weaker ones too: a frontier model can absorb sloppy tools and show parity where a weaker one shows an effect. Instruction cuts keep their own agreed check.",
  "display_name": "Where a claim spans models, check a harness change on weaker ones too"
 },
 {
  "slug": "proposer-new-mechanisms-no-delegation",
  "draft": "One loop tells an agent proposer to build new mechanisms rather than parameter-only variants, which it reports mostly regressed or tied (unmeasured), to work in its main session so constraints are not lost in delegation, and to report past iterations.",
  "display_name": "One loop's proposer builds new mechanisms and does not delegate"
 },
 {
  "slug": "trial-metric-passively-first",
  "draft": "A proposed check: measure a cheap metric on existing runs for variation and alignment with the intended outcome; correlation alone does not validate it for optimization.",
  "display_name": "A proposed check for a cheap optimization metric"
 },
 {
  "slug": "shadow-challenger-on-disagreements",
  "draft": "Run a challenger policy in shadow beside the incumbent; count only candidates where the two disagree, and run the union of both sides' requested evaluations so neither side's outcomes are censored, only where each evaluation is safe and permitted.",
  "display_name": "Compare a shadow challenger policy where it disagrees with the incumbent"
 }
]
```

## Closeout queue (reviewer-accepted 2026-11-27 at 0a227e0e; review/codex-review/improving-the-harness-5-audit-2026-11-27.md)
- Accepted as unapplied candidates for the improving-the-harness theme closeout only: the 15 drafts above, with their display names, and the 9 typed metadata entries in review/improving-the-harness-5-metadata-2026-11-27.json.
- Signed, via ./sb propose and owner acceptance (4): search-on-denser-proxy, regularize-search-moves, promote-loosely-select-at-the-end, rescore-earlier-tasks-after-evolving. Direct edits with History (11): select-changes-with-the-deployed-agent, flat-curve-is-not-convergence, evaluate-some-of-what-the-filter-skips, explore-skipped-at-fixed-rate, paired-replay-every-pair-wins, minimum-edit-size-rule, gate-consolidation-on-replayed-tasks, judge-harness-changes-on-weaker-models, proposer-new-mechanisms-no-delegation, trial-metric-passively-first, shadow-challenger-on-disagreements; select-changes-with-the-deployed-agent keeps its READ record and gate-consolidation-on-replayed-tasks its historical reworded record and the dropped concepts/ archive, with no proposal.
- Refreshes: five new title-citation text refreshes (context-engineering/2, context-engineering/3, context-engineering/9, verification/7, map/3); agent-memory/7 already queued and covering its citation and item changes. The /1 to /4 queues are unchanged. Cumulative improving-the-harness queue: 61 drafts (11 signed), 38 metadata fields, one historical Notes replacement, ten refreshes (evaluation/8, harness-engineering/3, agent-memory/7, verification/6, evaluation/1, context-engineering/2, context-engineering/3, context-engineering/9, verification/7, map/3).
