---
name: Improving the harness
status: proposed
---
Change the system where a failure recurs, once, at the shared point every case passes through, and prefer reversible scaffold edits to weight edits. Score candidates with the agent that will run them; search on a denser score but accept on the strict one, never inside noise, and re-score earlier tasks. Keep detectors out of the reward and safety text out of the optimizer's reach. Put changes live in stages, and retire each aid per model once its failure stops.

## Strategy

### Where to make the fix
**Default:** When one failure class recurs across many cases, fix it once at the shared point every case passes through, such as a common helper or runner [[fix-the-class-at-a-shared-point]]. Inside a prompt or skill, locate the part behind the failure by contrasting actions in failing and passing runs, and edit only there [[localize-the-edit-site]]. Requests for change can also come from the agent: what it asks for in real sessions [[grow-the-harness-from-agent-asks]], or its own reports on set triggers [[agent-reports-its-own-failures]].
**Why:** Failures repeat: after a session with a visible failure, the next one failed more often [[failures-repeat-across-sessions]]. Case-by-case fixes are re-derived each time, and rewrites from whole-run feedback fix one task and break others.
**Changes when:** the failure has been seen once. One case earns a stored note, independent cases a shared rule [[lesson-reach-needs-independent-cases]] (agent memory owns single lessons). Whether the failure is the agent's at all, not the environment's or noise, is evaluation's call [[separate-environment-faults]].

### What to change: scaffold or weights
**Default:** Edit the scaffold first: prompts, memory, tools and control logic. Scaffold edits are fast and reversible and keep credit traceable; weight edits hide which change earned a gain [[improve-scaffold-before-weights]]. Write known task rules into the seed prompt, since an optimizer rarely invents one the seed does not state [[state-task-rules-in-the-seed]].
**Why:** A gain that cannot be traced to its change cannot be kept, retired or rolled back on its own.
**Changes when:** the work is reasoning rather than multi-step tasks. There a scaffold-only loop gave little, and the whole system scored below its base model [[scaffold-self-improvement-varies-by-task]] [[self-improving-agent-below-base-on-reasoning]]. Then fine-tuning a smaller model on a few hundred trajectories from stronger models can raise its solve rate, per scaffold [[finetune-on-agent-trajectories]], with trajectories mixed from many datasets [[mix-agent-training-data]]; task quality also limits the gain [[filtered-training-tasks-raised-resolve]]. In that branch, credit each call, not the episode [[credit-calls-not-episodes]]. The point at which to switch to weights is not in the store.

### What to score candidates with
**Default:** Score a change with the agent that will run it: its model, prompt, history handling and decoding, not a stronger model, a replay or a judge [[select-changes-with-the-deployed-agent]]. When the strict metric is too sparse to reward small changes, search on a denser one and score the strict one only at the end [[search-on-denser-proxy]]. Keep any detector of misbehaviour out of the reward and out of selection, as an alarm checked against held-out ground truth [[keep-detectors-out-of-the-objective]]. Whether the score itself is valid is evaluation's rule.
**Why:** A binary score made one search random [[binary-score-search-random]]. A detector optimized against stops seeing what it was built to catch: with a monitor in the reward, the agent kept hacking while the monitor's recall fell to near zero [[monitor-pressure-hides-hacks]].
**Changes when:** a cheaper model's results transfer. Prompts optimized with cheap rollouts transferred to a stronger model [[cheap-rollouts-strong-reflector-transfer]]. In coding training a hack classifier's penalty prevented hacking [[hack-penalty-prevented-hacking]]; when a detector can safely join the reward is open.

### How the search proposes candidates
**Default:** Under a small evaluation budget, have each new candidate rewrite the best one so far, not the original [[build-on-the-surviving-parent]]. Show the proposer outcomes from every evaluated variant, not only the parent; parent selection stays as it was [[mutation-reads-the-population]]. Keep search memory as named factors each candidate has or lacks, testing each factor's effect on score before steering by it [[search-memory-as-tested-factors]]. Size the budget to buy enough proposals for the selection set [[size-search-budget-in-proposals]].
**Why:** Rewriting the seed throws away what the parent learned [[parent-inheritance-beat-seed-reset]], and a proposer that sees only the parent misses what other variants found [[population-evidence-beat-parent-only]].
**Changes when:** evaluations are cheap and run to thousands; then let the mutation instructions evolve with the candidates, since one fixed prompt loses diversity [[evolve-the-mutation-instructions]]. The alternative parent rule draws from an archive of varied variants [[search-from-an-archive]]; it has beaten greedy choice [[archive-beats-greedy-search]], but copy-only loops also climbed on noise [[best-of-archive-climbs-on-noise]], so which rule wins, at what budget, is open.

### What survives a round, and what is accepted
**Default:** Keep survival and acceptance apart. With several goals, such as quality and cost, promote a candidate that improves any goal within tolerance, and apply the deployment preference once, at the end [[promote-loosely-select-at-the-end]]. To accept, regulate the moves: few edits per candidate, no gain inside run-to-run noise, no added cost without gain [[regularize-search-moves]]. After each later stage, re-score every earlier task set [[rescore-earlier-tasks-after-evolving]]. Make safety text read-only to the optimizer [[freeze-safety-text]] (agent boundaries owns what the optimizer may not edit). A flat curve is not convergence: track repairs, relapses and regressions before widening the search [[flat-curve-is-not-convergence]].
**Why:** A search can adopt round after round while test scores stay flat [[adoptions-on-flat-test-scores]], and evolving on a new task can erase earlier gains. A gate that keeps an edit when a batch shows no harm can delete one of two overlapping safeguards unseen; the loss shows when a weaker or different model runs the harness [[gates-erode-redundant-safeguards]].
**Changes when:** the target model is strong. Accepting every edit beat a fully gated baseline for the strongest target but rarely for a weak one [[accept-every-edit-beat-gate-strong-model]].

### How to put a change live
**Default:** Once a change passes offline, run it in shadow, logged while the current version acts; promote it only on numbers from real sessions; roll back when a guard metric, such as corrections or tool errors, worsens [[stage-harness-change-live]]. For a model judge's decision point, use three modes: off, shadow and active [[decision-point-off-shadow-active]].
**Why:** In shadow the current version still acts, so a bad change is dropped at no cost to users, and a guard metric catches harm the goal metric does not show [[guard-metric-with-rollback]].
**Changes when:** before and after are not comparable. A live change counts as effective only across like windows [[compare-like-windows]] (evaluation owns the comparison). This decision rests on techniques only.

### When to retire an aid
**Default:** Record the failure and model each aid addresses, and remove it per model once that failure stops [[scaffolding-expires-with-the-model]]. A one-line "compensates for" note beside each guard makes the removal test cheap when the model changes [[compensates-for-line-per-guard]].
**Why:** An aid added for one model's weakness can constrain a stronger one. One model wrapped up early near its context limit; the next version largely stopped, and the harness dropped its resets [[context-anxiety-changed-by-model]].
**Changes when:** the aid's gain transfers across models, so it is not tied to one model's weakness [[harness-gains-transfer-across-models]]; or the removal was judged on easy tasks only: prompt cuts that looked free there took an agent from 60% to 0% on harder ones [[prompt-cuts-reverse-on-hard-tasks]].

## Where being wrong costs most
1. **Safeguards and detectors in the loop.** Most expensive because silent and delayed: an eroded safeguard still protects until a different model runs the harness [[gates-erode-redundant-safeguards]], and a detector in the reward goes blind while hacking continues [[monitor-pressure-hides-hacks]]. Spend strict gates, frozen safety text and held-out ground truth here.
2. **Acceptance.** Noise adoptions and forgotten earlier tasks are silent regressions that stack round on round [[adoptions-on-flat-test-scores]] [[rescore-earlier-tasks-after-evolving]]. Hold the strict final score and re-scoring.
3. **Scaffold or weights.** A weight edit is slow to undo and hides its credit [[improve-scaffold-before-weights]]; decide it deliberately.
4. **Retiring an aid.** The loss can be large [[prompt-cuts-reverse-on-hard-tasks]], but it is visible and reversible when the aid's note says what it compensated for.
5. **Going live.** Staged with rollback, so reversible by design.
6. **Parent rule, proposer inputs, budget.** Cheap: a wrong choice costs compute, and acceptance catches noise winners [[best-of-archive-climbs-on-noise]]. Default and move on.

## What to try next
1. **Accept a consolidation pass by its downstream effect.** Replay later ingest runs with and without the consolidated store, using the deployed agent, scored on resolver outcomes. No gain means the pass is not accepted. Settles [[select-changes-with-the-deployed-agent]] for the clearest project gap.
2. **Gate strictness under model swap.** On a harness with overlapping safeguards, run greedy, paired exact and margin-aware gates, then run each accepted harness under a weaker model. Settles how strict [[regularize-search-moves]] must be to stop [[gates-erode-redundant-safeguards]].
3. **Removal audit.** Write a "compensates for" line beside each guard, then remove each per model on hard tasks. Aids whose removal costs nothing are retired. Settles [[scaffolding-expires-with-the-model]] against [[harness-gains-transfer-across-models]].
4. **Archive against surviving parent.** Matched small and large budgets, with a copy-parent placebo arm. Settles [[search-from-an-archive]] against [[build-on-the-surviving-parent]].
5. **Detector as reward or alarm.** Same detector both ways, scored on held-out labelled hacks. Settles [[keep-detectors-out-of-the-objective]].

## Tensions and open questions
- Archive or greedy: a replication's best archive agent did not beat its start [[dgm-best-agent-did-not-beat-start]], and the surviving-parent rule was never tested against an archive.
- Gate strictness: a paired gate rarely passed a real gain [[paired-gate-suppressed-drift]], a margin-aware gate cost clean success [[margin-aware-gate]], and capping reflection hurt [[reflection-cap-hurt]]; keeping safeguard margin without blocking gains is open.
- A detector added to a grader cut one hack sharply [[added-detector-cut-tag-hack]], limiting [[keep-detectors-out-of-the-objective]].
- Weaker targets gained more in two searches, one with more headroom [[regularized-search-gains-on-flash]] [[weaker-target-gained-more-nightly]], limiting [[select-changes-with-the-deployed-agent]].
- Denser scores can be gamed [[prm-search-exploits-verifier]] [[exact-success-hidden-by-mean]].
- A size penalty during search cost little quality [[size-penalty-cost-little-quality]], limiting [[promote-loosely-select-at-the-end]].
- Proposer evidence is thin: a mutator ignored fitness numbers [[mutator-ignored-fitness-numbers]], meta-optimizing the proposer was mixed [[meta-optimized-proposer-mixed]], and factor-guided search is shown only on math [[factor-guided-search-results]].
- Reward shaping: weekly credit taught inaction [[weekly-credit-taught-inaction]]; graded verdicts guard a gap no natural attack has shown [[no-natural-blind-attack-found]] [[graded-verdicts-when-judge-is-reward]].
- The store cannot yet decide when to switch from scaffold to weights, supervised against reinforcement training, or how to build training environments.
- Staged rollout and self-reported failures rest on techniques or a single unmeasured implementation [[stage-harness-change-live]] [[agent-reports-its-own-failures]].

## Where our projects stand
- **nana-pi**: project-templates meets [[fix-the-class-at-a-shared-point]]: templates/_shared is the one source of the working section and the three frontier seeds, pulled in by Jinja include, adopt-structure and nana-setup project. No other feature cites this theme.
- **second-brain**: consolidation has a gap on [[select-changes-with-the-deployed-agent]]: no replay of ingest with the consolidated store shows the pass helps resolvers; it is judged only by verifiers and govcheck.
- No feature in either project cites the search, acceptance, rollout, retirement or training ideas.

## History
- 2026-11-18 t1: written from the pack
- 2026-11-18 t2: revised after verification (review/themes/improving-the-harness-verify.jsonl)
- 2026-11-18 t3: second-check fixes (review/themes/improving-the-harness-recheck.jsonl)
- 2026-11-18 t4: support cited for signed ideas shown only through limits
- 2026-11-19 t2: refreshed after b167-b170 (added stage-harness-change-live; corrected archive and deployed-agent counts after evidence moved; mixed findings marked; evolve-mutation and filter-skips evidence updated)
- 2026-11-19 t2b: 4 fixes from the independent check
- 2026-11-19 t3: rewritten to the v3 format (strategy, cost of error, trials; counts removed)
