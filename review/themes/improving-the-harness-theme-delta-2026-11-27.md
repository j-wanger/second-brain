# Improving the harness theme: framing changes of 2026-11-27

Source: sources/owner/2026-11-27-walkthrough-improving-the-harness-1-improvement-triggers.md (owner answer "Yes" on improving-the-harness/1), for the summary's opening sentence, the triggers-and-fix section's heading, Default, Why and Changes when, the prioritization tension (agreed policy, limited comparative evidence for particular methods) and the nana-pi readout (marked a prior assessment against the earlier text, not rechecked). sources/owner/2026-11-27-walkthrough-improving-the-harness-2-scaffold-and-model.md (owner answer "Yes" on improving-the-harness/2), for the summary's scaffold-or-model clause, the supporting-system-or-model section's heading, Default, Why and Changes when (the credit-per-call rule left to a later decision), its cost line and the training tension. sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md (owner answer "Agreed" on improving-the-harness/3), for the candidate-generation section's heading, Default, Why and Changes when, and trial 4 (optional, scoped, no run authorized). sources/owner/2026-11-27-walkthrough-improving-the-harness-4-proposer-context.md (owner answer "Yes" on improving-the-harness/4), for the known-requirements sentence in the supporting-system-or-model section (no seed-rule requirement) and its positive rule (useful authorized criteria and feedback, withheld material kept out of every optimizer context path, roles and origin clear, labels neither authority nor enforcement); to fit the Strategy cap, that section's credit-per-call pointer was removed (the rule stays with a later decision) and two of its phrases were shortened without change of meaning. sources/owner/2026-11-27-walkthrough-improving-the-harness-5-acceptance.md (owner answer "Agreed" on improving-the-harness/5), for the summary's acceptance sentence, the scoring section's first two sentences, the exploration-and-acceptance section's Default (stepping stones, screen misses, proportionate acceptance, rechecks by reach and consequences, independent acceptance and the agreed cut and control paths kept, flat curve with valid stopping) and its Changes when (evidence of reliability and benefit at full cost; the confounded sweep; model strength alone not loosening acceptance), the safeguards, acceptance and parent-rule cost lines, and trials 1 and 2 (optional, not run, results scoped to their setting). sources/owner/2026-11-27-walkthrough-improving-the-harness-6-objectives-and-signals.md (owner answer "Yes" on improving-the-harness/6), for the summary's objective sentence (fit-for-purpose signals and independent outcome evidence; safety text kept out of the optimizer's reach), the scoring section's detector sentence and Changes when (a detector may join an objective when justified and checked; one classifier penalty, no immunity guarantee), trial 5 (optional, not run, scoped to its setting), the detector and reward-shaping tensions (constructed stretches under tested assumptions), and the scoring Why and safeguards cost line scoped to their studied settings; and, for improving-the-harness/5, the second-brain project line marked as an earlier assessment against replaced acceptance policy, not rechecked, with proportionate evidence as the current need. sources/owner/2026-11-27-walkthrough-improving-the-harness-7-rollout-and-recovery.md (owner answer "Yes" on improving-the-harness/7), for the summary's rollout clause (into use proportionately, with usable stop and recovery; the /6 objective and /5 acceptance clauses each trimmed by one word to fit the summary cap), the go-live section's Default (exact admitted change through the authorized path, simplest rollout managing consequences, usable stop and recovery, actual running version checked; off, shadow and active one possible judge design), Why and Changes when (suitable comparisons or qualified conclusions, per evaluation), and cost line 5 (shadow limits harm only where its permitted effects are enforced; restoring the harness need not undo past effects). Compared with themes/improving-the-harness.md at dfbce0b3; each block's Before is an exact run of lines in that file and replacing them in order rebuilds the current file byte for byte (checked). The agreed theme record consumption/agreed.json theme:improving-the-harness is unchanged and no live acceptance is created.

## Changes (16 blocks)
- Before:

      Fix a recurring failure once, at the shared point every case passes through, and prefer reversible scaffold edits to weight edits. Score candidates with the agent that will run them; search on a denser score but accept on the strict one, never inside noise, and re-score earlier tasks. Keep detectors out of the reward and safety text out of the optimizer's reach. Put changes live in stages, and retire each aid per model once its failure stops.

  After:

      Act on a real need, risk or opportunity; fix the actual mechanism at a fitting scope; choose scaffold or model changes by need. Accept changes on evidence fitting the configuration and claim, honest about exposure and uncertainty, checking what they could break. Optimize intended outcomes with fit-for-purpose signals and independent outcome evidence; keep safety text out of the optimizer's reach. Put changes into use proportionately, with usable stop and recovery, and retire each aid per model once its failure stops.

- Before:

      ### Where to make the fix
      **Default:** When one failure class recurs across many cases, fix it once at the shared point every case passes through, such as a common helper or runner [[fix-the-class-at-a-shared-point]]. Inside a prompt or skill, locate the part behind the failure by contrasting actions in failing and passing runs, and edit only there [[localize-the-edit-site]]. Requests for change can also come from the agent: what it asks for in real sessions [[grow-the-harness-from-agent-asks]], or its own reports on set triggers [[agent-reports-its-own-failures]].
      **Why:** Failures repeat: after a session with a visible failure, the next one failed more often [[failures-repeat-across-sessions]]. Case-by-case fixes are re-derived each time, and rewrites from whole-run feedback fix one task and break others.
      **Changes when:** the failure has been seen once. One case earns a stored note, independent cases a shared rule [[lesson-reach-needs-independent-cases]] (agent memory owns single lessons). Whether the failure is the agent's at all, not the environment's or noise, is evaluation's call [[separate-environment-faults]].

  After:

      ### What triggers a change, and where to fix it
      **Default:** Start from a useful need, risk or opportunity: failures, rework, owner corrections and agent requests, but also successful approaches, new requirements and chances to simplify. Capture signals from existing records and attributed reports, automating where that helps [[close-the-production-loop]]; a report prompts investigation without proving its diagnosis. One credible irreversible or compounding failure gets prompt containment and investigation or a bounded trial; other work is weighed by consequence, and a clear correction need not wait to recur. An agent's request is evidence of a need, not a build order [[grow-the-harness-from-agent-asks]], as are its own reports on set triggers [[agent-reports-its-own-failures]]. Fix the actual mechanism at a fitting scope: a shared point where cases truly share a cause [[fix-the-class-at-a-shared-point]], otherwise local or coordinated fixes. Contrasting failing and passing runs is one way to find the part to edit [[localize-the-edit-site]], not a requirement.
      **Why:** Failures repeat: after a session with a visible failure, the next one failed more often [[failures-repeat-across-sessions]], though repetition alone does not show a shared cause. Copies of one rule drift apart [[rule-lists-in-three-places-drifted]], and in one study localized edits regressed fewer tasks than rewrites from whole-run feedback [[localized-skill-edits-fewer-regressions]].
      **Changes when:** cases only look alike: co-failure is a clue, not proof [[flaky-suite-runs-fail-together]]. For a learned lesson, one case earns a stored note and independent cases a shared rule [[lesson-reach-needs-independent-cases]] (agent memory owns single lessons). Whether the failure is the agent's at all, not the environment's or noise, is evaluation's call [[separate-environment-faults]].

- Before:

      ### What to change: scaffold or weights
      **Default:** Prefer scaffold edits (prompts, memory, tools, control logic) where credit must stay traceable: they are fast and reversible; weight edits hide which change earned a gain [[improve-scaffold-before-weights]]. Write known task rules into the seed prompt, since an optimizer rarely invents one the seed does not state [[state-task-rules-in-the-seed]].
      **Why:** A scaffold edit can be removed and scored on its own; a gain inside the weights cannot be measured that way [[ablation-ladder]].
      **Changes when:** the work is reasoning rather than multi-step tasks. There a scaffold-only loop gave little, and the whole system scored below its base model [[scaffold-self-improvement-varies-by-task]] [[self-improving-agent-below-base-on-reasoning]]; whether weights help there, and when to switch, is not in the store. For coding agents, fine-tuning a smaller model on a few hundred trajectories from stronger models raised solve rates, per scaffold [[finetune-on-agent-trajectories]]; mixing trajectories from many datasets mostly, not always, gained [[mix-agent-training-data]] [[combined-env-datasets-mostly-gained]], and task quality limits the gain [[filtered-training-tasks-raised-resolve]]. In that branch, credit each call, not the episode [[credit-calls-not-episodes]].

  After:

      ### What to change: supporting system, model or both
      **Default:** Choose by need and expected value, neither lever inherently better: clearer requirements, context, tools or workflow, a suitable existing model, training, or a combination, preferring the simplest adequate one on quality and total cost [[improve-scaffold-before-weights]]. Record model, adapter, file, data and recipe versions, and credit the whole tested change unless evidence separates contributions [[ablation-ladder]]. Make known requirements clear rather than leaving search to guess them [[state-task-rules-in-the-seed]]; give useful authorized criteria and feedback, keeping withheld material out of every optimizer context path [[optimizer-prompts-omit-measurement]], and each text's role and origin clear, labels granting neither authority nor enforcement [[label-each-text-with-its-role]]. Choose and check training data for the intended work, keeping generated material labelled and preserving cases important to the objective [[mix-agent-training-data]].
      **Why:** The evidence does not establish a universal order. A scaffold-only loop gave little on reasoning, scoring below its base model [[scaffold-self-improvement-varies-by-task]] [[self-improving-agent-below-base-on-reasoning]]; a few hundred stronger-model trajectories lifted a smaller coding model, per scaffold [[finetune-on-agent-trajectories]]; joint prompt-and-weight tuning beat either alone in small-model pipelines [[optimize-scaffold-and-weights-together]].
      **Changes when:** our comparisons favour another lever, or costs, data or interfaces change: mixing trajectory sources mostly, not always, gained [[mix-agent-training-data]] [[combined-env-datasets-mostly-gained]] and task quality limited the gain [[filtered-training-tasks-raised-resolve]]; one small-scale study did not detect a difference from weakly checked trajectories, which establishes neither equivalence nor acceptance [[unverified-trajectories-still-teach]].

- Before:

      **Default:** Score a change with the agent that will run it: its model, prompt, history handling and decoding, not a stronger model, a replay or a judge [[select-changes-with-the-deployed-agent]]. When the strict metric is too sparse to reward small changes, search on a denser one and score the strict one only at the end [[search-on-denser-proxy]]. Keep any detector of misbehaviour out of the reward and out of selection, as an alarm checked against held-out ground truth [[keep-detectors-out-of-the-objective]]. Whether the score itself is valid is evaluation's rule.
      **Why:** A binary score made one search random [[binary-score-search-random]]. A detector optimized against stops seeing what it was built to catch: with a monitor in the reward, the agent kept hacking while the monitor's recall fell to near zero [[monitor-pressure-hides-hacks]].
      **Changes when:** a cheaper model's results transfer. Prompts optimized with cheap rollouts transferred to a stronger model [[cheap-rollouts-strong-reflector-transfer]]. In coding training a hack classifier's penalty prevented hacking [[hack-penalty-prevented-hacking]]; when a detector can safely join the reward is open.

  After:

      **Default:** Check a change on the configuration that will run it; other models, replays or judges help only where valid [[select-changes-with-the-deployed-agent]]. A denser valid proxy can guide search when the strict metric is too sparse, but acceptance checks the strict requirements [[search-on-denser-proxy]]. A detector may join an objective only when justified and checked, with independent outcome evidence and flagged and unflagged cases examined [[keep-detectors-out-of-the-objective]]. Whether the score itself is valid is evaluation's rule.
      **Why:** A binary score made one search random [[binary-score-search-random]]. A detector optimized against can stop seeing what it was built to catch: in one study, with a monitor in the reward, the agent kept hacking while the monitor's recall fell to near zero [[monitor-pressure-hides-hacks]].
      **Changes when:** a cheaper model's results transfer. Prompts optimized with cheap rollouts transferred to a stronger model [[cheap-rollouts-strong-reflector-transfer]]. A hack classifier's penalty prevented hacking in one coding setup [[hack-penalty-prevented-hacking]], without guaranteeing immunity to evasion.

- Before:

      ### How the search proposes candidates
      **Default:** Under a small evaluation budget, have each new candidate rewrite the best one so far, not the original [[build-on-the-surviving-parent]]. Show the proposer outcomes from every evaluated variant, not only the parent; parent selection stays as it was [[mutation-reads-the-population]]. Keep search memory as named factors each candidate has or lacks, testing each factor's effect on score before steering by it [[search-memory-as-tested-factors]]. Size the budget to buy enough proposals for the selection set [[size-search-budget-in-proposals]].
      **Why:** Rewriting the seed throws away what the parent learned [[parent-inheritance-beat-seed-reset]], and a proposer that sees only the parent misses what other variants found [[population-evidence-beat-parent-only]].
      **Changes when:** evaluations are cheap and run to thousands; then let the mutation instructions evolve with the candidates, since one fixed prompt loses diversity [[evolve-the-mutation-instructions]]. The alternative parent rule draws from an archive of varied variants [[search-from-an-archive]]; it has beaten greedy choice [[archive-beats-greedy-search]], but copy-only loops also climbed on noise [[best-of-archive-climbs-on-noise]], so which rule wins, at what budget, is open.

  After:

      ### How a search generates candidates
      **Default:** Search only when worthwhile, with no required proposal count; report actual exploration: one proposal may suffice but is not a broad search [[size-search-budget-in-proposals]]. Build on useful work with no forced parent rule: the current best [[build-on-the-surviving-parent]], an earlier version, a restart or varied candidates [[search-from-an-archive]], recording origins. Give the proposer the evidence it needs, including other variants' outcomes where relevant [[mutation-reads-the-population]], without treating parent selection as acceptance. Memory may hold summaries, lessons, hypotheses or factors, hypotheses labelled and factors not presumed causal [[search-memory-as-tested-factors]].
      **Why:** Building on the parent beat rewriting the seed where seeds hid rules, less on public tasks [[parent-inheritance-beat-seed-reset]], and wider evidence beat parent-only feedback in a few runs [[population-evidence-beat-parent-only]].
      **Changes when:** added machinery earns its cost: one study evolved the mutation instructions at thousands of cheap evaluations, a scale, not a threshold [[evolve-the-mutation-instructions]]. Archives have beaten greedy choice [[archive-beats-greedy-search]], but copy-only loops also climbed on noise [[best-of-archive-climbs-on-noise]]; claiming an archive benefit needs evidence isolating it.

- Before:

      **Default:** Keep survival and acceptance apart. With several goals, such as quality and cost, promote a candidate that improves any goal within tolerance, and apply the deployment preference once, at the end [[promote-loosely-select-at-the-end]]. To accept, regulate the moves: few edits per candidate, no gain inside run-to-run noise, no added cost without gain [[regularize-search-moves]]. After each later stage, re-score every earlier task set [[rescore-earlier-tasks-after-evolving]]. Make safety text read-only to the optimizer [[freeze-safety-text]], though neighbouring text can still reverse a frozen rule [[neighbour-text-reversed-a-rule]] (agent boundaries owns what the optimizer may not edit). A flat curve is not convergence: track repairs, relapses and regressions before widening the search [[flat-curve-is-not-convergence]].

  After:

      **Default:** Keep exploration and acceptance apart: a candidate improving one goal may stay as a stepping stone, final requirements applying at acceptance [[promote-loosely-select-at-the-end]], and a screen's misses are checked by permitted means [[evaluate-some-of-what-the-filter-skips]]. Accept on proportionate evidence; regulating moves can limit overfitting [[regularize-search-moves]], but no single statistical gate is compulsory, non-detection is not equivalence and missing evidence is not a pass. Recheck relevant earlier capabilities and final combinations by reach and consequences; no average erases a mandatory failure [[rescore-earlier-tasks-after-evolving]]. Independent acceptance, the agreed instruction-cut checks and protected-control paths stay; frozen safety text helps [[freeze-safety-text]], though neighbouring text can still reverse a frozen rule [[neighbour-text-reversed-a-rule]] (agent boundaries owns what the optimizer may not edit). A flat curve is not convergence, though stopping for cost is valid [[flat-curve-is-not-convergence]].

- Before:

      **Changes when:** the target model is strong. Accepting every edit beat a fully gated baseline for the strongest target but rarely for a weak one [[accept-every-edit-beat-gate-strong-model]], so a looser performance gate is worth testing there; the finding does not touch frozen safety text.

  After:

      **Changes when:** evidence shows another gate keeps reliability and benefit at full cost. Accepting every edit beat gating for the strongest target in one confounded, descriptive sweep [[accept-every-edit-beat-gate-strong-model]]; model strength alone does not loosen acceptance.

- Before:

      **Default:** Once a change passes offline, run it in shadow, logged while the current version acts; promote it only on numbers from real sessions; roll back when a guard metric, such as corrections or tool errors, worsens [[stage-harness-change-live]]. For a model judge's decision point, use three modes: off, shadow and active [[decision-point-off-shadow-active]].
      **Why:** In shadow the current version still acts; a guard metric watched beside the goal metric gives a rollback trigger [[guard-metric-with-rollback]]. No stored finding measures it catching a regression.
      **Changes when:** the store holds no condition; this rests on techniques only. Promotion numbers count only across like windows, evaluation's rule [[compare-like-windows]].

  After:

      **Default:** Activate the exact admitted change through the authorized path, by the simplest rollout managing its consequences: direct use with outcome checks, shadow, limited exposure or gradual expansion [[stage-harness-change-live]]. Keep a usable stop and recovery, and check what is actually running. Off, shadow and active modes are one possible design for a model judge's decision point [[decision-point-off-shadow-active]].
      **Why:** Offline checks missed a live regression in vendor accounts [[postmortem-change-passed-evals-regressed-live]]; a guard metric beside the goal metric gives one rollback trigger, unmeasured [[guard-metric-with-rollback]].
      **Changes when:** applied rollouts show missed regressions or uncontrolled trial effects. Promotion numbers need suitable comparisons or qualified conclusions, per evaluation [[compare-like-windows]].

- Before:

      1. **Safeguards and detectors in the loop.** Most expensive because silent and delayed: an eroded safeguard still protects until a different model runs the harness [[gates-erode-redundant-safeguards]], and a detector in the reward goes blind while hacking continues [[monitor-pressure-hides-hacks]]. Spend strict gates, frozen safety text and held-out ground truth here, and watch the text beside frozen rules [[neighbour-text-reversed-a-rule]].

  After:

      1. **Safeguards and detectors in the loop.** Most expensive because silent and delayed: an eroded safeguard still protects until a different model runs the harness [[gates-erode-redundant-safeguards]], and a detector in the reward can go blind while hacking continues, as in one coding study [[monitor-pressure-hides-hacks]]. Spend protected-control paths, margin-preserving checks, frozen safety text and held-out ground truth here, since statistical strictness alone does not preserve a safeguard, and watch the text beside frozen rules [[neighbour-text-reversed-a-rule]].

- Before:

      3. **Acceptance.** Noise adoptions and forgotten earlier tasks are silent regressions that stack round on round [[adoptions-on-flat-test-scores]] [[rescore-earlier-tasks-after-evolving]]. Hold the strict final score and re-scoring.
      4. **Scaffold or weights.** A weight edit is slow to undo and hides its credit [[improve-scaffold-before-weights]]; decide it deliberately.
      5. **Going live.** Shadow is reversible by design; rollback reverts the harness, not what an active change already did, so the cost sits in the active stage [[decision-point-off-shadow-active]].
      6. **Parent rule, proposer inputs, budget.** Cheaper: a wrong rule mainly wastes compute, provided the strict acceptance above holds; without it, best-of-archive scores climb on noise [[best-of-archive-climbs-on-noise]].

  After:

      3. **Acceptance.** Noise adoptions and forgotten earlier tasks are silent regressions that stack round on round [[adoptions-on-flat-test-scores]] [[rescore-earlier-tasks-after-evolving]]. Hold proportionate acceptance and relevant rechecks; missing evidence is not a pass.
      4. **Supporting system or model.** Training costs data, compute and upkeep up front, and both trained versions and interacting scaffold edits can be hard to attribute [[improve-scaffold-before-weights]]; record versions and decide on total cost.
      5. **Going live.** Shadow limits harm only where its permitted effects are actually enforced; restoring the harness need not undo what an active change already did, so the cost sits in the active stage [[decision-point-off-shadow-active]].
      6. **Parent rule, proposer inputs, budget.** Cheaper: a wrong rule mainly wastes compute, provided the acceptance above holds; without it, best-of-archive scores climb on noise [[best-of-archive-climbs-on-noise]].

- Before:

      1. **Deployed agent against a cheap scorer.** Score the same candidates with the deployed agent and with cheap-model rollouts plus a strong reflector. If the rankings agree, cheap scoring may drive search, with the deployed agent kept for acceptance. Settles [[select-changes-with-the-deployed-agent]] against [[cheap-rollouts-strong-reflector-transfer]].
      2. **Gate strictness under model swap.** On a harness with overlapping safeguards, run greedy, paired exact and margin-aware gates, then run each accepted harness under a weaker model. If only a stricter gate keeps protection there, it becomes the acceptance default. Settles how strict [[regularize-search-moves]] must be to stop [[gates-erode-redundant-safeguards]].

  After:

      1. **Deployed agent against a cheap scorer** (optional; not run). Score the same candidates with the deployed agent and with cheap-model rollouts plus a strong reflector. If the rankings agree in that setting, cheap scoring may drive search there, with acceptance still on the intended configuration. Settles [[select-changes-with-the-deployed-agent]] against [[cheap-rollouts-strong-reflector-transfer]].
      2. **Gate strictness under model swap** (optional; not run). On a harness with overlapping safeguards, run greedy, paired exact and margin-aware gates, then run each accepted harness under a weaker model. If only a stricter gate keeps protection there, that informs gate choice in that setting, not a universal default or any control change. Settles how strict [[regularize-search-moves]] must be to stop [[gates-erode-redundant-safeguards]].

- Before:

      4. **Archive against surviving parent.** Matched small and large budgets, with a copy-parent placebo arm. If the archive wins only at the large budget, the parent rule switches by budget. Settles [[search-from-an-archive]] against [[build-on-the-surviving-parent]].
      5. **Detector as reward or alarm.** Same detector both ways, scored on held-out labelled hacks. If recall holds and hacking falls with it in the reward, a detector may join the reward. Settles [[keep-detectors-out-of-the-objective]].

  After:

      4. **Archive against surviving parent** (optional; no run is authorized by the decision). Matched small and large budgets, with a copy-parent placebo arm. If the archive wins only at the large budget, that informs parent choice in that setting; no switch is mandatory. Settles [[search-from-an-archive]] against [[build-on-the-surviving-parent]].
      5. **Detector as reward or alarm** (optional; not run). Same detector both ways, scored on held-out labelled hacks. If recall holds and hacking falls with it in the reward, that supports this detector's use in that setting, with independent outcome checks kept. Settles [[keep-detectors-out-of-the-objective]].

- Before:

      - A detector added to a grader cut one hack sharply [[added-detector-cut-tag-hack]], limiting [[keep-detectors-out-of-the-objective]].

  After:

      - A detector added to a grader cut one hack sharply [[added-detector-cut-tag-hack]], resistance to continued optimization unmeasured [[keep-detectors-out-of-the-objective]].

- Before:

      - Reward shaping: weekly credit taught inaction [[weekly-credit-taught-inaction]], limiting [[credit-calls-not-episodes]]; graded verdicts guard a gap no natural attack has shown [[no-natural-blind-attack-found]] [[graded-verdicts-when-judge-is-reward]].
      - The store cannot yet decide when to switch from scaffold to weights, supervised against reinforcement training, or how to build training environments.
      - How to rank change requests by recurrence and cost (corrections, abandoned work, expected harm) is not in the store; failures do repeat [[failures-repeat-across-sessions]] (see the map).

  After:

      - Reward shaping: weekly credit taught inaction [[weekly-credit-taught-inaction]], limiting [[credit-calls-not-episodes]]; graded verdicts exposed constructed score stretches under tested assumptions, no natural attack has shown the gap, and no scale guarantees gaming resistance [[no-natural-blind-attack-found]] [[graded-verdicts-when-judge-is-reward]].
      - Choosing scaffold, model or both by need and total cost is agreed; the store has little comparative evidence on our work for when training pays off, supervised against reinforcement training, or how to build training environments.
      - Prioritizing change requests by consequence, recurrence, likely benefit and total cost is agreed, with no mandatory formula; comparative evidence for particular prioritization methods remains limited. Failures do repeat [[failures-repeat-across-sessions]] (see the map).

- Before:

      - **nana-pi**: project-templates meets [[fix-the-class-at-a-shared-point]]: templates/_shared is the one source of the working section and the three frontier seeds, pulled in by Jinja include, adopt-structure and nana-setup project. No other feature cites this theme.
      - **second-brain**: consolidation has a gap on [[select-changes-with-the-deployed-agent]]: no replay of ingest with the consolidated store shows the pass helps resolvers; it is judged only by verifiers and govcheck. Next step: replay later ingest runs with and without the consolidated store, using the deployed agent, scored on resolver outcomes; no gain means the pass is not accepted.

  After:

      - **nana-pi** (a prior assessment against the earlier text, not rechecked): project-templates meets [[fix-the-class-at-a-shared-point]]: templates/_shared is the one source of the working section and the three frontier seeds, pulled in by Jinja include, adopt-structure and nana-setup project. No other feature cites this theme.
      - **second-brain**: an earlier assessment, against since-replaced acceptance policy and not rechecked, marked consolidation failing [[select-changes-with-the-deployed-agent]] for lack of a deployed-agent ingest replay; it is judged by verifiers and govcheck. Current need: proportionate evidence for consolidation's intended benefits and requirements; replaying later ingest runs with and without it is one possible method, not a mandated run.

- Before:

      - 2026-11-18 p: signed off in the Atlas

  After:

      - 2026-11-18 p: signed off in the Atlas
      - 2026-11-27 (improving-the-harness/1 walkthrough): summary, the triggers-and-fix section, the ranking tension and the nana-pi readout aligned with the owner-approved decision (sources/owner/2026-11-27-walkthrough-improving-the-harness-1-improvement-triggers.md); the theme record is re-recorded at the theme closeout.
      - 2026-11-27 (improving-the-harness/2 walkthrough): summary, the supporting-system-or-model section, its cost line and the training tension aligned with the owner-approved decision (sources/owner/2026-11-27-walkthrough-improving-the-harness-2-scaffold-and-model.md); the theme record is re-recorded at the theme closeout.
      - 2026-11-27 (improving-the-harness/3 walkthrough): the candidate-generation section and trial 4 aligned with the owner-approved decision (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md); the theme record is re-recorded at the theme closeout.
      - 2026-11-27 (improving-the-harness/4 walkthrough): the known-requirements sentence in the supporting-system-or-model section aligned with the owner-approved decision and extended with its positive rule (authorized criteria and feedback, withheld material kept out of every optimizer context path, roles and origin clear, labels neither authority nor enforcement); the credit-per-call pointer and two phrases of that section shortened to fit the cap (sources/owner/2026-11-27-walkthrough-improving-the-harness-4-proposer-context.md); the theme record is re-recorded at the theme closeout.
      - 2026-11-27 (improving-the-harness/5 walkthrough): the summary's acceptance sentence, the scoring and acceptance sections' Defaults and the acceptance Changes when (independent acceptance and the agreed cut and control paths kept; gate strength not loosened by model strength), cost lines 1, 3 and 6, and trials 1 and 2 (optional, not run, scoped) aligned with the owner-approved decision (sources/owner/2026-11-27-walkthrough-improving-the-harness-5-acceptance.md); the theme record is re-recorded at the theme closeout.
      - 2026-11-27 (improving-the-harness/6 walkthrough): the summary's objective sentence, the scoring section's detector sentence and Changes when, trial 5 (optional, not run, scoped) and two tensions aligned with the owner-approved decision (sources/owner/2026-11-27-walkthrough-improving-the-harness-6-objectives-and-signals.md); the theme record is re-recorded at the theme closeout.
      - 2026-11-27 (improving-the-harness/6 review): the scoring Why, the safeguards cost line and the reward-shaping tension scoped to their studied settings; the second-brain project line marked as an earlier assessment against replaced acceptance policy, not rechecked, with proportionate evidence as the current need (improving-the-harness/5).
      - 2026-11-27 (improving-the-harness/7 walkthrough): the summary's rollout clause (usable stop and recovery), the go-live section's Default (off, shadow and active one possible judge design), Why and Changes when (suitable comparisons or qualified conclusions), and cost line 5 (shadow limits harm only where its permitted effects are enforced) aligned with the owner-approved decision (sources/owner/2026-11-27-walkthrough-improving-the-harness-7-rollout-and-recovery.md); the theme record is re-recorded at the theme closeout.
