---
name: Evaluation
status: proposed
---
A score is a claim to check against the decision it carries. Read failed runs before building evaluators. Fix the answers before the run, out of the agent's reach, and test as broadly as the claim. Score what the system must do, per class, at the end of the run, with spread and cost beside it. Trust no number the grading code and run record have not earned. Credit a gain by adding parts one at a time.

## Strategy

### What to read before measuring
**Default:** Start from real failed traces, not a metric. Note each one's first error, group the notes into a few named categories and count them; fix plain bugs directly and build evaluators only for the categories that remain [[error-analysis-before-evaluators]]. For one failed run, label the earliest step it never recovers from, with one cause from a fixed list; recovered errors and later symptoms are not the cause [[label-first-unrecoverable-step]]. When a failure involves information, ask first whether the agent found it, then whether it used it [[separate-retrieval-from-use]].
**Why:** An evaluator built before reading failures measures what is easy to score. Most action faults are fallout from earlier errors [[action-faults-mostly-fallout]], so a symptom labelled as the cause sends the fix to the wrong place.
**Changes when:** traces are long. Locating the step gets unreliable as traces grow [[attribution-falls-with-trace-length]], so a step label on a long trace is weak evidence (see Tensions).

### What to score
**Default:** Make what the system must do the headline and what it must not do a guard [[obligations-before-prohibitions]]. Check each demand given to the agent in the output, not only whether the task passed [[score-each-demand]]. Report per question or task class, never one weighted composite [[no-weighted-composite-score]]. In a multi-turn run, judge what holds at the end [[score-final-state]]. Score the output the agent gives in real use, not a pick among offered options [[open-output-over-multiple-choice]]. Write down each score's definition: what is counted, unit, denominator, match rule, tool and version [[state-the-score-definition]]. Where one label dominates, print the trivial answer's score beside every rate [[trivial-baseline-beside-skewed-scores]].
**Why:** A do-nothing agent passes every prohibition [[do-nothing-agent-scored-38]], and an average hides a change that helps one class and hurts another [[aggregate-hides-opposite-type-effects]].
**Changes when:** the system's shape adds a failure an end score cannot show. Count correction rounds when back-and-forth is costly [[count-feedback-rounds]]; grade a streaming decision as it stood then [[score-decisions-as-made]]; score memory at several points as facts are added, changed and aged out [[evaluate-memory-over-time]]; track code structure with a deterministic measure beside the pass rate [[passing-code-still-erodes]] [[agent-code-more-verbose-and-eroded]], though which measure predicts outcomes is open [[erosion-barely-predicts-outcomes]].

### Where the answers come from
**Default:** Fix answers before the run. Plant known items at labelled places in realistic filler, so finding them and the final answer both score exactly [[planted-ground-truth]]; model judges could not tell injected bugs from historical ones [[injected-bugs-pass-as-historical]]. Label the items a task needed, independent of any system being compared [[label-independent-of-compared-systems]]. Pin answers from live sources with a cutoff, snapshot or immutable IDs [[pin-live-answers-in-time]]. Where people label, have several label an overlapping sample and read a judge's agreement against theirs [[measure-labeller-agreement]].
**Why:** Labels drawn from one system's output favour it: what only the others find scores as wrong [[pooled-labels-favour-lexical]].
**Changes when:** the claim is about real failures. A rule clean on planted controls held for only about half its flags on real runs [[planted-flags-held-half-on-real-runs]], so a planted catch rate is not yet a real-case rate.

### Whether the test can carry the claim
**Default:** Hold out data as general as the claim: unseen samples for one distribution, unseen tasks for a domain, unseen domains for a general claim [[holdout-matches-the-claim]]. Probe a model's familiarity with a public benchmark's answers before trusting its score [[benchmark-contamination]], and write a benchmark's retirement criteria when you build it [[plan-benchmark-retirement]]. Memory the agent learns, and any helper that prepares its context or simulates the user, must not see test labels [[freeze-memory-before-scoring]]. Check each task's instruction against its hidden tests [[task-instruction-matches-hidden-tests]] and close easier routes to the goal [[close-easier-paths-to-the-goal]]. Before comparing arms, verify from the trajectories that each got only its intended context [[verify-arm-isolation]].
**Why:** Without this, hardcoding the benchmark scores well: an authored corpus scored perfectly while one real pair scored poorly [[authored-corpus-perfect-score-real-pair]], and one contaminated baseline run made a gap that vanished when it was excluded [[contaminated-run-made-the-gap]].
**Changes when:** the claim is that a security defence works. Then the holdout is an attacker who knows the design and adapts [[test-defenses-against-adaptive-attackers]].

### Whether to trust the instrument and the record
**Default:** Register every run before it starts and keep every outcome, including skips, timeouts and infrastructure failures, then audit the wins for shortcuts [[preregister-runs-keep-failures]]. Check the grading, logging, replay and costing code with invariants: the graded fraction, a replay that reproduces recorded results, who wrote each record [[check-the-scoring-instrument]]. Record harness and model version with every result and compare within one version [[record-harness-version]]. Report environment faults apart from agent faults [[separate-environment-faults]]. Compare conditions under one fixed judge and re-score a headline gain under a second [[compare-within-one-judge]]; when the judge may have changed, rescore frozen anchors [[anchors-separate-judge-drift]].
**Why:** This code fails silently yet prints a plausible number; one audit failed most agent benchmarks it checked on outcome validity [[agent-benchmarks-mostly-invalid]]. Dropping invalid runs reversed one study's advice [[dropping-invalid-runs-reversed-advice]], and the same model scored differently in agent mode and one-shot [[agent-mode-beat-one-shot-api]].
**Changes when:** an anomaly may be real behaviour. A model billed no reasoning because it chose not to reason [[no-reasoning-text-was-a-choice]]; check before calling it an instrument fault.

### How many runs, at what cost
**Default:** Report the spread with each score, from repeats or intervals [[small-gaps-need-intervals]]; below a few hundred items use a Wilson or Beta-posterior interval [[small-n-needs-exact-intervals]]. Run each task several times and report the chance all k tries succeed beside the mean [[report-repeat-success]]. When many variants are compared, the best looks better than it is, and a test sized for one comparison does not cover it [[many-comparisons-inflate-the-best]]. Report cost beside accuracy and compare with simple baselines on the same budget [[cost-beside-accuracy]]; judge a change to one part by the whole run's time, calls and cost [[judge-part-changes-by-whole-run]]. Stop repeating on what the result is used for, since a score's precision and a comparison's outcome settle at different points [[stop-repeats-on-the-decision]].
**Why:** On a few hundred items a gap of a few points is often noise; a mean hides an agent that solves a task only sometimes [[leaderboard-pass4-far-below-pass1]]; a higher score may come only from more calls.
**Changes when:** the comparison is paired and the systems agree on most items. A paired test can then detect a smaller gap [[agreement-sets-paired-power]].

### How to credit a gain
**Default:** Score a ladder: baseline, then each ingredient added separately [[ablation-ladder]]. Snapshot and verify state after a stage and run each later stage on its own copy [[fork-state-per-stage]]. Assign each mechanism or failure to a layer by the run boundary: inside one run is the harness, across runs is the cross-run layer [[attribute-by-run-boundary]]. Count a live change as effective only across comparable before and after windows [[compare-like-windows]], and rule out noise and outside drift before calling a replay difference a regression [[replay-diff-regression-noise-or-drift]].
**Why:** Part of a named gain often comes from a better prompt or more compute; in one defence, removing only a prompt addendum returned evals to about base rates [[ablation-left-only-prompt-acting]]. Misplaced credit keeps the wrong part.
**Changes when:** ingredients interact. Cuts made together broke a relay that one-at-a-time ablation missed [[joint-cuts-missed-by-single-ablation]]; no idea says when to test combinations.

## Where being wrong costs most
1. **The instrument and leakage** (trust, claim). Most expensive because silent: broken grading or a contaminated arm prints a plausible number and every later decision inherits it [[agent-benchmarks-mostly-invalid]] [[contaminated-run-made-the-gap]]. Spend checks here first: registration, invariants, arm isolation.
2. **Ground truth.** Biased labels are systematic, so more runs make them look surer, not truer [[pooled-labels-favour-lexical]]; a planted rate taken for a real rate overstates a checker [[planted-flags-held-half-on-real-runs]].
3. **Credit.** Wrong attribution keeps a part that did nothing or drops one that mattered jointly; it surfaces late, when the part is removed [[joint-cuts-missed-by-single-ablation]].
4. **What to score.** Costly when a composite or a prohibition-only headline hides harm, but visible once per-class obligations are printed [[aggregate-hides-opposite-type-effects]].
5. **Repeats, intervals, stopping and cost reporting.** Cheap and reversible: a rerun corrects them. Default and move on, except when many variants compete, where a noise winner gets adopted [[best-of-archive-climbs-on-noise]].
6. **Error analysis.** Cheapest: a wrong category costs one more reading pass.

## What to try next
1. **Planted against real.** Run a planted round through the whole current pipeline end to end, then hand-check a sample of real-run flags from the same batches. If real-case precision falls well below the planted catch rate, planted rates are reported only beside a real-case check. Settles [[planted-ground-truth]] and [[holdout-matches-the-claim]].
2. **A rule change across like windows.** Compare batches before and after one rule change, matched in source mix, with an interval on each rate and batches grouped by harness version. Settles [[compare-like-windows]] and tests [[record-harness-version]] and [[small-gaps-need-intervals]] in use.
3. **First-step labelling reliability.** Two independent labellers on the same failed traces, split by trace length, against a hypothesis-led rerun [[counterfactual-rerun-attribution]]. Low agreement on long traces would make the step label a short-trace default. Settles [[label-first-unrecoverable-step]] and fills the labelling-protocol gap [[measure-labeller-agreement]].
4. **Joint against single cuts.** On one harness, ablate parts one at a time and in pairs. A joint break the ladder misses would add a pairwise step. Settles when [[ablation-ladder]] needs combinations.

## Tensions and open questions
- Whether a planted catch rate must be checked against real cases before it is trusted is undecided [[instructed-bugs-easier-than-accidental]] [[injected-bug-sets-half-unparsable]].
- First-step labelling is signed, but people agree on the step only moderately [[earliest-error-labels-moderate-agreement]] and model detectors find it weakly [[critical-step-detection-weak]]; whether a counterfactual rerun does better is open [[counterfactual-rerun-attribution]].
- The ladder assumes parts add: memory that helped weaker models hurt the strongest [[experience-memory-hurt-strong-models]], and a skill library's gain depended on the backbone [[skill-gains-depended-on-backbone]].
- Cheap evaluation against full, budget-matched scoring: adaptive selection helps only early [[adaptive-eval-gain-is-early]] and stratified subsets still miss by several points [[subset-stratified-by-past-outcome]]; subsets suit trends, not decisions.
- Stopping rules can call a score precise too soon [[stopping-intervals-undercover]]; how much evidence a given use needs has no rule beyond [[stop-repeats-on-the-decision]].
- Which structural measure tracks erosion is open [[agent-human-pr-metrics-similar]].
- A harness swap can show no effect [[harness-swap-no-more-chains]], which limits [[record-harness-version]].
- Log-based process scores largely echo outcomes [[process-ranking-echoed-outcome]] and a judge excused retry loops [[judge-excused-retry-loops]]; [[score-process-from-the-log]] stays a diagnostic.
- Whether harness cues change behaviour enough to matter is unmeasured [[minimize-eval-to-production-gap]].

## Where our projects stand
**second-brain.** `measure` meets [[no-weighted-composite-score]]. It is partial on [[obligations-before-prohibitions]] (none lines unjudged, recall unmeasured), [[small-gaps-need-intervals]] (no interval printed on any rate), [[cost-beside-accuracy]] (tokens recorded, not beside verdicts), [[record-harness-version]] (hashes recorded, batches not compared by version) and [[evaluate-memory-over-time]] (older decisions never re-judged). `planted-tests` meets [[small-n-needs-exact-intervals]], [[trivial-baseline-beside-skewed-scores]], [[plant-a-fault-to-run-the-recovery-path]] and [[planted-ground-truth]] (one labeller, one round, scoring rule written after the run); it is partial on [[holdout-matches-the-claim]]: no plant runs the whole current pipeline. `preregistered-batches` meets [[record-harness-version]] and is partial on [[preregister-runs-keep-failures]] (an unlisted logged source is not caught; open overwrites a manifest) and [[fork-state-per-stage]] (cross-lane merges stop one batch being reverted alone). `batch-verifier` meets [[separate-retrieval-from-use]]; `process-audits` meets [[error-analysis-before-evaluators]] but has a gap on [[compare-like-windows]]; `concept-atlas` meets [[score-final-state]]. `workflow-gates` is partial on [[no-weighted-composite-score]] (its stop rule pools wrong and missed); `govcheck` is partial on [[label-independent-of-compared-systems]] (its required set comes from stale features by the same orchestrator).

**nana-pi.** `lane-records` is partial on [[cost-beside-accuracy]] (cost per build, not beside review or land outcomes) and [[record-harness-version]] (model recorded, not pack or prompt version).

Gaps with no feature: instrument checks, repeat success, contamination, memory freezing, many-comparison correction and the ablation ladder.

## History
- 2026-11-18 t1: written from the pack
- 2026-11-18 t2: revised after verification (review/themes/evaluation-verify.jsonl)
- 2026-11-18 t3: second-check fix (review/themes/evaluation-recheck.jsonl)
- 2026-11-18 t4: support cited for signed ideas shown only through limits
- 2026-11-19 t2: refreshed after b167-b170 (added labeller agreement, instruction-test match, benchmark retirement, arm isolation, score definition, environment faults and one-judge comparison; mixed findings marked; counts for stopping, erosion and process scores corrected; planted-tests statuses updated)
- 2026-11-19 t2b: 6 fixes from the independent check
- 2026-11-19 t3: rewritten to the v3 format (strategy, cost of error, trials; counts removed)
