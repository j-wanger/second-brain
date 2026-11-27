# Evaluation theme: framing changes of 2026-11-26

Source: sources/owner/2026-11-26-walkthrough-evaluation-1-cases-and-checks.md (owner answer "Yes" on evaluation/1), for the opening's measuring sentence, the cases-and-checks section's heading, Default, Why and Changes when, the failure-reading cost line, trial 3 and two project grades (marked as prior assessments against the earlier text, not rechecked); sources/owner/2026-11-26-walkthrough-evaluation-2-task-difficulty.md (owner answer "Yes" on evaluation/2, applied 2026-11-27), for the per-group reporting (now carried into the evaluation/3 what-to-score Default), the difficulty tension and one cases-and-checks phrase shortened to fit the cap without change of meaning; sources/owner/2026-11-27-walkthrough-evaluation-3-measurement-and-reporting.md (owner answer "Yes" on evaluation/3, applied 2026-11-27), for the opening's scoring sentence, the what-to-score Default, Why and Changes when, the what-to-score cost line, the lost-requirements tension moved from that Default, the bounded process-score tension and a note on prior project grades. sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md (owner answer "Agreed" on evaluation/4, applied 2026-11-27), for the test-claim section's Default, Why (the hardcoding example now cites benchmarks-without-holdout, not the authored-corpus transfer finding) and Changes when. sources/owner/2026-11-27-walkthrough-evaluation-5-reference-and-run-integrity.md (owner answer "Yes" on evaluation/5, applied 2026-11-27), for the opening's answers sentence, the where-the-answers-come-from and trust-the-instrument sections' Default and Why, the instrument cost line's checks and the prior-grades notes, including the nana-pi grade. sources/owner/2026-11-27-walkthrough-evaluation-6-uncertainty-and-evidence.md (owner answer "Agreed" on evaluation/6, applied 2026-11-27), for the how-many-runs section's Default and Why, the repeats cost line, the cheap-evaluation tension and the prior-grades note. sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md (owner answer "Yes" on evaluation/7, applied 2026-11-27), for the credit-a-gain section's Default, Why and Changes when, the runs section's cost line, the ablation tension, the like-windows and joint-cuts trials and the projects gap line. sources/owner/2026-11-27-walkthrough-evaluation-8-real-use-and-human-effort.md (owner answer "Agreed" on evaluation/8, applied 2026-11-27), for the real-use tension replacing the open production question and the stopping tension shortened to fit; the projects grades caveat broadened to every idea revised in this walkthrough (no grade rechecked). sources/owner/2026-11-27-walkthrough-evaluation-9-recovery-and-handoff.md (owner answer "Yes" on evaluation/9, applied 2026-11-27), for the recovery-and-handoff item in where being wrong costs most. The evaluation theme closeout repairs from the reviewer's full read (2026-11-27): the summary's credit sentence, trial 1 and its tension, the first-step and harness-swap tensions, the handoffs boundary sentence removed, and the projects readouts marked prior assessments. The pulls of the closeout phases (2026-11-27) added two History lines, status agreed -> proposed -> agreed, with no text change. The reviewer's working-draft findings are applied. Compared with themes/evaluation.md at da0191ad; each block's Before is an exact run of lines in that file and replacing them in order rebuilds the current file byte for byte (checked). The agreed theme record consumption/agreed.json theme:evaluation is unchanged and no live acceptance is created.

## Changes (18 blocks)
- Before:

      A score is a claim to check against the decision it carries. Read failed runs before building evaluators. Fix the answers before the run, out of the agent's reach, and test as broadly as the claim. Score what the system must do, per class, at the end of the run, with spread and cost beside it. Trust no number the grading code and run record have not earned. Credit a gain by adding parts one at a time.

  After:

      A score is a claim to check against the decision it carries. Build cases from requirements and read failures. Validate time-appropriate references, protect answers meant to be withheld, correct them openly, and test as broadly as the claim. Score what the system must deliver and preserve, where it matters, with spread and cost beside it. Trust no number the grading code and run record have not earned. Credit the whole change; isolate contributions where the claim needs it.

- Before:

      ### What to read before measuring
      **Default:** Start from real failed traces. Note each one's first error, group the notes into a few named categories and count them; fix plain bugs directly and build evaluators only for the categories that remain [[error-analysis-before-evaluators]]. For one failed run, label the earliest step it never recovers from, with one cause from a fixed list; recovered errors and later symptoms are not the cause [[label-first-unrecoverable-step]]. When a failure involves information, ask first whether the agent found it, then whether it used it [[separate-retrieval-from-use]].
      **Why:** Checks built from unread or misread failures flag the wrong things [[code-checks-from-unconfirmed-reports-flagged-correct-items]]. Most action faults are fallout from earlier errors [[action-faults-mostly-fallout]], so a symptom labelled as the cause sends the fix to the wrong place.
      **Changes when:** traces are long. Locating the step gets unreliable as traces grow [[attribution-falls-with-trace-length]], so a step label on a long trace is a hypothesis, not a finding; whether a rerun from that step settles it is open [[counterfactual-rerun-attribution]].

  After:

      ### Where cases and checks come from
      **Default:** Draw cases from intended uses, constraints, existing tests, real successes and failures, user feedback and credible outside examples; test key risks and new capabilities before failures where justified, recording each case's origin and claim. Read a failure's record before it becomes a rule, keeping planted, synthetic and unconfirmed reports apart from real incidents; group patterns where that helps prioritize, weighing severity, exposure and frequency [[error-analysis-before-evaluators]]. Diagnose from cited events: the first mistake, first symptom and point beyond recovery can differ, causes may be several or unknown, and labels need reliability checks before consequential reliance [[label-first-unrecoverable-step]]. Where information matters, judge finding, receiving, using and benefiting apart [[separate-retrieval-from-use]]. Keep confirmed failures as regression cases beside successes and must-not-trigger cases [[bad-runs-become-regression-cases]], and check synthetic cases for realism [[structured-synthetic-eval-inputs]].
      **Why:** Checks built from unread or misread failures flag the wrong things [[code-checks-from-unconfirmed-reports-flagged-correct-items]]. In one labelled set, most action faults were fallout from earlier errors [[action-faults-mostly-fallout]], so a symptom labelled as the cause sends the fix to the wrong place.
      **Changes when:** traces are long. Locating the step gets unreliable as traces grow [[attribution-falls-with-trace-length]], so a long-trace step label is a hypothesis, not a finding; a controlled rerun may strengthen it, but one changed outcome does not settle it [[counterfactual-rerun-attribution]]. Familiar replays alone carry no broader claim.

- Before:

      **Default:** Headline first: what the system must do, with what it must not do as a guard [[obligations-before-prohibitions]], reported per question or task class, never one weighted composite [[no-weighted-composite-score]]. In a multi-turn run, judge what holds at the end [[score-final-state]], on the output the agent gives in real use, not a pick among offered options [[open-output-over-multiple-choice]]. Write down each score's definition: what is counted, unit, denominator, match rule, tool and version [[state-the-score-definition]]. Then add the diagnostics: check each demand given to the agent, not only whether the task passed [[score-each-demand]], since success can hide lost requirements [[compaction-loss-hidden-by-success]] (but see [[violations-flat-across-turns]]), and count correction rounds, not only the final pass [[count-feedback-rounds]]. Add, by system shape: grade a streaming decision as it stood then [[score-decisions-as-made]]; score memory at several points as facts are added, changed and aged out [[evaluate-memory-over-time]]; track code structure with a deterministic measure beside the pass rate [[passing-code-still-erodes]] [[agent-code-more-verbose-and-eroded]].
      **Why:** A do-nothing agent scored points on one benchmark, because impossible tasks passed on unchanged state [[do-nothing-agent-scored-38]], and an average hides a change that helps one class and hurts another [[aggregate-hides-opposite-type-effects]].
      **Changes when:** one label dominates. A raw rate then misleads; print the trivial answer's score beside every rate [[trivial-baseline-beside-skewed-scores]].

  After:

      **Default:** Measure what the system must accomplish, preserve or avoid; safety and permission requirements stay binding, a warranted refusal or no action can succeed, and empty work earns no credit where work was required [[obligations-before-prohibitions]]. Score the output real use produces; options, hints or isolated steps show only scoped or discrete-decision success [[open-output-over-multiple-choice]]. Judge the delivered result, keeping relevant intermediate obligations, regressions and harms, not ordinary revision [[score-final-state]]; grade streaming decisions on what was known then [[score-decisions-as-made]]; test the memory stages relevant to the claim [[evaluate-memory-over-time]]. Define each score and how partial, skipped and missing results count [[state-the-score-definition]]. Report groups, requirements or dimensions apart where a total hides a weakness; a justified, visible weighted score can help [[no-weighted-composite-score]]. Choose diagnostics for the decisions they inform: each demand [[score-each-demand]], correction rounds, failed work kept [[count-feedback-rounds]], and code structure as a validated proxy [[passing-code-still-erodes]] [[agent-code-more-verbose-and-eroded]].
      **Why:** On one benchmark a do-nothing agent scored points because impossible tasks passed on unchanged state [[do-nothing-agent-scored-38]], and in one study an average hid a change that helped one question type and hurt another [[aggregate-hides-opposite-type-effects]].
      **Changes when:** one label dominates. A raw rate then misleads; show a suitable trivial baseline and the consequential misses and false alarms [[trivial-baseline-beside-skewed-scores]].

- Before:

      **Default:** Fix answers before the run. Plant known items at labelled places in realistic filler, so finding them and the final answer both score exactly [[planted-ground-truth]]; model judges could not tell injected bugs from historical ones [[injected-bugs-pass-as-historical]]. Label the items a task needed, independent of any system being compared [[label-independent-of-compared-systems]] (producer bias was small in one mutant study [[mutant-generator-swap-barely-moved]]). Pin answers from live sources with a cutoff, snapshot or immutable IDs [[pin-live-answers-in-time]]. Where people label, have several label an overlapping sample and read a judge's agreement against theirs [[measure-labeller-agreement]].
      **Why:** Labels drawn from one system's output favour it: what only the others find scores as wrong [[pooled-labels-favour-lexical]].

  After:

      **Default:** Check reference answers against the task's requirements and evidence; compared systems may suggest but not validate candidates; valid answers missing from the reference count [[label-independent-of-compared-systems]] (producer bias was small in one mutant study [[mutant-generator-swap-barely-moved]]). For changing facts, establish the relevant time and keep evidence [[pin-live-answers-in-time]]. Plants are optional probes: verify each is detectable; a location match is not understanding [[planted-ground-truth]]; in one test, model judges could not tell injected bugs from historical ones [[injected-bugs-pass-as-historical]]. Check consequential or ambiguous human labels independently, for example on an overlapping sample [[measure-labeller-agreement]].
      **Why:** On one relabelled dataset, labels pooled from some systems favoured them: what only the others found scored as wrong [[pooled-labels-favour-lexical]].

- Before:

      **Default:** Hold out data as general as the claim: unseen samples for one distribution, unseen tasks for a domain, unseen domains for a general claim [[holdout-matches-the-claim]]. Probe a model's familiarity with a public benchmark's answers before trusting its score [[benchmark-contamination]], and write a benchmark's retirement criteria when you build it [[plan-benchmark-retirement]]. Memory the agent learns, and any helper that prepares its context or simulates the user, must not see test labels [[freeze-memory-before-scoring]]. Check each task's instruction against its hidden tests [[task-instruction-matches-hidden-tests]] and close easier routes to the goal [[close-easier-paths-to-the-goal]]. Before comparing arms, verify from the trajectories that each got only its intended context [[verify-arm-isolation]].
      **Why:** Without this, hardcoding the benchmark scores well [[authored-corpus-perfect-score-real-pair]], and one contaminated baseline run made a gap that shrank to non-significance when it was excluded [[contaminated-run-made-the-gap]].
      **Changes when:** the claim is that a security defence works. Then the holdout is an attacker who knows the design and adapts [[test-defenses-against-adaptive-attackers]].

  After:

      **Default:** Back a claim with evidence as general as it: independent cases across relevant projects, task types or domains for broader claims, regression and practice results for narrower ones [[holdout-matches-the-claim]]. Availability and training dates are clues to memorisation, not proof [[benchmark-contamination]]; revisit reused benchmarks when exposure, tuning, saturation or new needs weaken them [[plan-benchmark-retirement]]. Keep unintended answers and future information out of scored decisions via memory, helpers or simulated users [[freeze-memory-before-scoring]]. Expected behaviour follows from the accessible task and contract [[task-instruction-matches-hidden-tests]]; close routes bypassing the claimed skill, allowing legitimate simpler ones [[close-easier-paths-to-the-goal]]. Check arms' setup, access and trajectories; a clean scan is not proof [[verify-arm-isolation]].
      **Why:** On one web benchmark, the top agent hardcoded site-specific policies [[benchmarks-without-holdout]], and one contaminated baseline run made a gap that shrank to non-significance when excluded [[contaminated-run-made-the-gap]].
      **Changes when:** the claim is resistance to an adapting attacker. Then test the adversary the claim covers; fixed attacks still catch regressions [[test-defenses-against-adaptive-attackers]].

- Before:

      **Default:** Register every run before it starts and keep every outcome, including skips, timeouts and infrastructure failures, then audit the wins for shortcuts [[preregister-runs-keep-failures]]. Check the grading, logging, replay and costing code with invariants: the graded fraction, a replay that reproduces recorded results, who wrote each record [[check-the-scoring-instrument]]. Record harness and model version with every result and compare within one version [[record-harness-version]]. Report environment faults apart from agent faults [[separate-environment-faults]]. Compare conditions under one fixed judge and re-score a headline gain under a second [[compare-within-one-judge]]; when the judge may have changed, rescore frozen anchors [[anchors-separate-judge-drift]], sampled often enough to out-run the main monitor [[sparse-anchors-blame-the-system]].
      **Why:** This code fails silently yet prints a plausible number; one audit failed most agent benchmarks it checked on outcome validity [[agent-benchmarks-mostly-invalid]]. Dropping invalid runs reversed one study's advice [[dropping-invalid-runs-reversed-advice]], and one model scored differently in agent mode and one-shot [[agent-mode-beat-one-shot-api]].

  After:

      **Default:** For a planned comparison, fix cases, measures, failure treatment and exclusions before inspecting results, label exploration and keep every attempt visible [[preregister-runs-keep-failures]]. Exercise grading, logging, replay and costing paths with correct, incorrect and missing cases, reusing reliable checks [[check-the-scoring-instrument]]. Record the effective model, harness and settings; compare versions with other conditions comparable or qualified [[record-harness-version]]. Attribute failures to environment, agent, both or unknown, counting faults the product must handle [[separate-environment-faults]]. Use common or reconciled scoring or keep results separate; a second judge can help with uncertainty [[compare-within-one-judge]], and frozen anchors are one way to catch judge drift [[anchors-separate-judge-drift]] [[sparse-anchors-blame-the-system]].
      **Why:** This code fails silently yet prints a plausible number; one author-judged audit found most of ten agent benchmarks invalid on outcome validity [[agent-benchmarks-mostly-invalid]]. Dropping invalid runs reversed one study's advice [[dropping-invalid-runs-reversed-advice]], and one model scored differently in agent mode and one-shot [[agent-mode-beat-one-shot-api]].

- Before:

      **Default:** Report the spread with each score, from repeats or intervals [[small-gaps-need-intervals]]; below a few hundred items use a Wilson or Beta-posterior interval [[small-n-needs-exact-intervals]]. Run each task several times and report the chance all k tries succeed beside the mean [[report-repeat-success]]. When many variants are compared, the best looks better than it is, and a test sized for one comparison does not cover it [[many-comparisons-inflate-the-best]]. Report cost beside accuracy and compare with simple baselines on the same budget [[cost-beside-accuracy]], under one run setup, since cache hits varied with concurrency [[first-call-cache-hits-varied-by-concurrency]]; judge a change to one part by the whole run's time, calls and cost [[judge-part-changes-by-whole-run]]. Stop repeating on what the result is used for, since a score's precision and a comparison's outcome settle at different points [[stop-repeats-on-the-decision]].
      **Why:** On a few hundred items a gap of a few points is often noise; a mean hides an agent that solves a task only sometimes [[leaderboard-pass4-far-below-pass1]]; a higher score may come only from more calls.

  After:

      **Default:** Keep observed counts apart from estimates; report uncertainty where the claim needs it [[small-gaps-need-intervals]]; at small sizes use a method whose assumptions fit, such as a Wilson or Beta-posterior interval where they hold [[small-n-needs-exact-intervals]]. Where consistency matters, report repeated success and retry costs [[report-repeat-success]]. The best of many variants or looks looks better than it is: confirm it independently, use a method accounting for selection, or keep it exploratory [[many-comparisons-inflate-the-best]]. Report the full relevant cost beside quality and compare with simple baselines [[cost-beside-accuracy]], with other conditions comparable, accounted for or claims qualified; in one study cache hits varied with concurrency [[first-call-cache-hits-varied-by-concurrency]]; a faster part need not make a faster run [[judge-part-changes-by-whole-run]]. Stop on what the result is used for, recording inconclusive stops [[stop-repeats-on-the-decision]].
      **Why:** On a few hundred items a gap of a few points is often noise; on one leaderboard a mean hid an agent that solved a task only sometimes [[leaderboard-pass4-far-below-pass1]]; a higher score may come only from more calls.

- Before:

      **Default:** Score a ladder: baseline, then each ingredient added separately [[ablation-ladder]]. Snapshot and verify state after a stage and run each later stage on its own copy [[fork-state-per-stage]]; fork time grows with disk size [[forkable-disk-size-sets-fork-time]]. Assign each mechanism or failure to a layer by the run boundary: inside one run is the harness, across runs is the cross-run layer [[attribute-by-run-boundary]]. Count a live change as effective only across comparable before and after windows [[compare-like-windows]], and rule out noise and outside drift before calling a replay difference a regression [[replay-diff-regression-noise-or-drift]].
      **Why:** Part of a named gain often comes from a better prompt or more compute; in one defence, removing only a prompt addendum returned evals to about base rates [[ablation-left-only-prompt-acting]].
      **Changes when:** ingredients interact. Cuts made together broke a relay that one-at-a-time ablation missed [[joint-cuts-missed-by-single-ablation]]; no idea says when to test combinations.

  After:

      **Default:** Credit the whole change unless evidence isolates a part; where a part's value matters, add or remove it fairly [[ablation-ladder]]. Fit state to the question: verified copies to isolate stages [[fork-state-per-stage]], weighing that fork time grew with disk size [[forkable-disk-size-sets-fork-time]], and the real sequence where recovery or learning matters. The run boundary can organize where failures appear and fixes belong, without proving cause [[attribute-by-run-boundary]]. For live changes use comparable windows or other suitable designs [[compare-like-windows]]; a noisy control or drift does not alone clear a replay difference [[replay-diff-regression-noise-or-drift]].
      **Why:** Part of a named gain can come from a better prompt or more compute; in one defence, removing only a prompt addendum returned evals to about base rates [[ablation-left-only-prompt-acting]].
      **Changes when:** parts interact. Cuts made together broke a relay that one-at-a-time ablation missed [[joint-cuts-missed-by-single-ablation]]; check combinations where justified.

- Before:

      1. **The instrument and leakage** (trust, claim). Most expensive because silent: broken grading or a contaminated arm prints a plausible number and every later decision inherits it [[agent-benchmarks-mostly-invalid]] [[contaminated-run-made-the-gap]]. Spend checks here first: registration, invariants, arm isolation.

  After:

      1. **The instrument and leakage** (trust, claim). Most expensive because silent: broken grading or a contaminated arm prints a plausible number and every later decision inherits it [[agent-benchmarks-mostly-invalid]] [[contaminated-run-made-the-gap]]. Spend checks here first: planned comparisons, measurement paths, arm isolation.

- Before:

      3. **Repeats and intervals.** Cheap to fix but silent: a noise gap gets adopted unless the spread is printed [[small-gaps-need-intervals]], worst when many variants compete [[best-of-archive-climbs-on-noise]]. Cheap only while exploring; once a score selects a change or justifies a release, the interval is required.
      4. **Error analysis.** A wrong category builds a check for the wrong failure [[code-checks-from-unconfirmed-reports-flagged-correct-items]]; cheap to redo if caught before the check is built and acted on.

  After:

      3. **Repeats and intervals.** Cheap to fix but silent: a noise gap gets adopted unless the spread is printed [[small-gaps-need-intervals]], worst when many variants compete [[best-of-archive-climbs-on-noise]]. Cheap only while exploring; once a score selects a change or justifies a release, its uncertainty must be shown in a form that fits the claim.
      4. **Reading failures.** A misread failure builds a check for the wrong thing [[code-checks-from-unconfirmed-reports-flagged-correct-items]]; cheap to redo if caught before the check is built and acted on.

- Before:

      6. **What to score.** Costly when a composite or a prohibition-only headline hides harm, but visible once per-class obligations are printed [[aggregate-hides-opposite-type-effects]].

  After:

      6. **What to score.** Costly when a total or a prohibition-only measure hides harm or a broken requirement, but visible once the relevant groups and obligations are shown [[aggregate-hides-opposite-type-effects]].
      7. **Recovery and handoff.** Costly when a few exposed cases or an unchanged diff pass for robust recovery or useful continuation: untriggered cases silently dropped [[plant-a-fault-to-run-the-recovery-path]], partial results met with confident fabrication [[partial-data-faults-drove-fabrication]], or a successor judged only by rediscovery [[score-resumption-after-handoff]]. Targeted cases can expose these problems before an incident.

- Before:

      1. **Planted against real.** Run a planted round through the whole current pipeline end to end, then hand-check a sample of real-run flags from the same batches. If real-case precision's interval sits below precision on planted controls, planted scores are reported only beside a real-case check. Settles [[planted-ground-truth]]; tests [[holdout-matches-the-claim]] in use.
      2. **A rule change across like windows.** Compare batches before and after one rule change, matched in source mix, with an interval on each rate and batches grouped by harness version. If the matched difference falls inside its interval where the unmatched one did not, rule changes count as effective only from matched windows. Settles [[compare-like-windows]] and tests [[record-harness-version]] and [[small-gaps-need-intervals]] in use.
      3. **First-step labelling reliability.** Two independent labellers on the same failed traces, split by trace length, against a hypothesis-led rerun [[counterfactual-rerun-attribution]]. Low agreement on long traces would make the step label a short-trace default. Settles [[label-first-unrecoverable-step]] and fills the labelling-protocol gap [[measure-labeller-agreement]].
      4. **Joint against single cuts.** On one harness, ablate parts one at a time and in pairs. A joint break the ladder misses would add a pairwise step. Settles when [[ablation-ladder]] needs combinations.

  After:

      1. **Planted against real.** Run a planted round through the whole current pipeline end to end, then hand-check a sample of real-run flags from the same batches. Compare real-case and planted precision with suitable uncertainty and scope the claim accordingly; controlled performance alone does not establish real-case reliability. Informs [[planted-ground-truth]]; tests [[holdout-matches-the-claim]] in use.
      2. **A rule change across like windows.** Compare batches before and after one rule change, grouped by harness version, estimating the effect with suitable uncertainty with and without accounting for source mix. If accounting for mix materially changes the estimate, rule-change claims would account for mix by matched windows or another suitable design; a lost significance is not proof of no benefit. Settles [[compare-like-windows]] and tests [[record-harness-version]] and [[small-gaps-need-intervals]] in use.
      3. **Diagnosis reliability.** On failed traces split by length, compare diagnoses with credible expected explanations, allowing several, disputed or unknown causes, with a controlled rerun where practical [[counterfactual-rerun-attribution]]. Poor long-trace reliability would limit consequential reliance on those labels, call for better evidence or keep them marked uncertain. Tests [[label-first-unrecoverable-step]] and the labelling-protocol gap [[measure-labeller-agreement]].
      4. **Joint against single cuts.** On one harness, ablate parts one at a time and in pairs. A joint break single cuts miss would show where combinations are worth checking. Settles when [[ablation-ladder]] needs combinations.

- Before:

      - How far planted scores carry to real cases is unmeasured here: instructed plants were easier than accidental bugs [[instructed-bugs-easier-than-accidental]] and injected bug sets were often unparsable [[injected-bug-sets-half-unparsable]]; trial 1 decides whether a real-case check becomes required.
      - First-step labelling is signed, but people agree on the step only moderately [[earliest-error-labels-moderate-agreement]] and model detectors find it weakly [[critical-step-detection-weak]]; whether a counterfactual rerun does better is open [[counterfactual-rerun-attribution]].
      - The ladder assumes parts add: memory that helped weaker models hurt the strongest [[experience-memory-hurt-strong-models]], and a skill library's gain depended on the backbone [[skill-gains-depended-on-backbone]].
      - Cheap evaluation against full, budget-matched scoring: whether adaptive selection helps beyond an early prior is contested [[adaptive-eval-gain-is-early]] [[fluid-beat-random-at-100-items]], and stratified subsets still miss by several points [[subset-stratified-by-past-outcome]]; subsets suit trends, not decisions.
      - Stopping rules can call a score precise too soon [[stopping-intervals-undercover]]; how much evidence a given use needs has no rule beyond [[stop-repeats-on-the-decision]].

  After:

      - How far planted scores carry to real cases is unmeasured: instructed plants were easier than accidental bugs [[instructed-bugs-easier-than-accidental]] and injected bug sets were often unparsable [[injected-bug-sets-half-unparsable]]; trial 1 informs how evidence transfers in this setting, not whether a real-case check is universally required.
      - First-step labels can be uncertain: people agree only moderately [[earliest-error-labels-moderate-agreement]], model detectors find it weakly [[critical-step-detection-weak]], and failures may have several or unknown causes; whether a counterfactual rerun does better is open [[counterfactual-rerun-attribution]].
      - Single-cut effects given the rest may not extend to combinations: memory that helped weaker models hurt the strongest [[experience-memory-hurt-strong-models]], and a skill library's gain depended on the backbone [[skill-gains-depended-on-backbone]].
      - Cheap against full scoring: whether adaptive selection helps beyond an early prior is contested [[adaptive-eval-gain-is-early]] [[fluid-beat-random-at-100-items]], and stratified subsets still miss by several points [[subset-stratified-by-past-outcome]]; subsets can estimate rates, not every-case success.
      - Stopping rules can call a score precise too soon [[stopping-intervals-undercover]]; evidence is sized to the decision [[stop-repeats-on-the-decision]].

- Before:

      - A harness swap can show no effect [[harness-swap-no-more-chains]], which limits [[record-harness-version]].
      - Log-based process scores largely echo outcomes [[process-ranking-echoed-outcome]] and a judge excused retry loops [[judge-excused-retry-loops]]; [[score-process-from-the-log]] stays a diagnostic.

  After:

      - A harness swap can show no measured effect [[harness-swap-no-more-chains]]; that qualifies attribution, not recording the version [[record-harness-version]].
      - In one study, log-based process rankings largely echoed outcome rankings [[process-ranking-echoed-outcome]], and a judge excused retry loops [[judge-excused-retry-loops]]; [[score-process-from-the-log]] is a diagnostic unless a process requirement is part of the intended result.

- Before:

      - Handoffs: whether one piece of work is right is verification's; whether to accept a change is improving the harness's, reusing the noise and window rules here. How to measure benefit to users in production is open (see the map).

  After:

      - Difficulty is assessed per task, agent and conditions: author labels and human time are provisional as agent difficulty until checked against outcomes, though human time still measures human effort [[check-difficulty-labels-against-outcomes]] [[human-time-is-a-chosen-difficulty-scale]], size proxies behave differently by setting [[understanding-not-editing-limits-agents]], and no universal decline with dependent steps is established [[success-decays-with-horizon]]; capped, refused and early failures stay visible as outcomes and show inherent difficulty only with supporting evidence [[task-hardness-by-spent-budget]], and tasks stay comparable for the question [[keep-eval-tasks-comparable-in-size]].
      - Whether task success hides lost requirements is mixed: it did after compaction [[compaction-loss-hidden-by-success]], but see [[violations-flat-across-turns]].
      - Real use: deployment claims need actual-use evidence; proxies alone do not establish oversight [[measure-oversight-in-deployment]]; reports show experience, savings need a comparison [[measure-tool-benefit-not-perceived]].

- Before:

      **second-brain.** `measure` meets [[no-weighted-composite-score]]. It is partial on [[obligations-before-prohibitions]] (none lines unjudged, recall unmeasured), [[small-gaps-need-intervals]] (no interval printed on any rate), [[cost-beside-accuracy]] (tokens recorded, not beside verdicts), [[record-harness-version]] (hashes recorded, batches not compared by version) and [[evaluate-memory-over-time]] (older decisions never re-judged). `planted-tests` meets [[small-n-needs-exact-intervals]], [[trivial-baseline-beside-skewed-scores]], [[plant-a-fault-to-run-the-recovery-path]] and [[planted-ground-truth]] (one labeller, one round, scoring rule written after the run); it is partial on [[holdout-matches-the-claim]]: no plant runs the whole current pipeline. `preregistered-batches` meets [[record-harness-version]] and is partial on [[preregister-runs-keep-failures]] (an unlisted logged source is not caught; open overwrites a manifest) and [[fork-state-per-stage]] (cross-lane merges stop one batch being reverted alone). `batch-verifier` meets [[separate-retrieval-from-use]]; `process-audits` meets [[error-analysis-before-evaluators]] but has a gap on [[compare-like-windows]]; `concept-atlas` meets [[score-final-state]]. `workflow-gates` is partial on [[no-weighted-composite-score]] (its stop rule pools wrong and missed); `govcheck` is partial on [[label-independent-of-compared-systems]] (its required set comes from stale features by the same orchestrator).

  After:

      All readouts are prior assessments, not rechecked here, and not automatically current gaps.

      **second-brain.** `measure` meets [[no-weighted-composite-score]]. It is partial on [[obligations-before-prohibitions]] (none lines unjudged, recall unmeasured), [[small-gaps-need-intervals]] (no interval printed on any rate), [[cost-beside-accuracy]] (tokens recorded, not beside verdicts), [[record-harness-version]] (hashes recorded, batches not compared by version) and [[evaluate-memory-over-time]] (older decisions never re-judged). `planted-tests` meets [[small-n-needs-exact-intervals]], [[trivial-baseline-beside-skewed-scores]], [[plant-a-fault-to-run-the-recovery-path]] and [[planted-ground-truth]] (one labeller, one round, scoring rule written after the run); it is partial on [[holdout-matches-the-claim]]: no plant runs the whole current pipeline. `preregistered-batches` meets [[record-harness-version]] and is partial on [[preregister-runs-keep-failures]] (an unlisted logged source is not caught; open overwrites a manifest) and [[fork-state-per-stage]] (cross-lane merges stop one batch being reverted alone). `batch-verifier` met [[separate-retrieval-from-use]]; `process-audits` met [[error-analysis-before-evaluators]] but has a gap on [[compare-like-windows]]; `concept-atlas` meets [[score-final-state]]. `workflow-gates` is partial on [[no-weighted-composite-score]] (its stop rule pools wrong and missed); `govcheck` is partial on [[label-independent-of-compared-systems]] (its required set comes from stale features by the same orchestrator).

- Before:

      Gaps with no feature: instrument checks, repeat success, contamination, memory freezing, many-comparison correction and the ablation ladder.

  After:

      Prior gaps with no feature (not a fresh runtime assessment): instrument checks, repeat success, contamination, memory freezing, many-comparison correction and component attribution.

- Before:

      - 2026-11-18 p: signed off in the Atlas

  After:

      - 2026-11-18 p: signed off in the Atlas
      - 2026-11-26: opening's measuring sentence, the cases-and-checks section (renamed from what to read before measuring), the failure-reading cost line, trial 3, the fallout claim's scope and two prior project grades aligned with evaluation/1 per owner walkthrough (sources/owner/2026-11-26-walkthrough-evaluation-1-cases-and-checks.md, "Yes"); the agreed theme record is unchanged until the evaluation theme closeout.
      - 2026-11-27: the what-to-score Default's per-group reporting where needed, one cases-and-checks phrase shortened to fit the cap, and a difficulty tension aligned with evaluation/2 per owner walkthrough (sources/owner/2026-11-26-walkthrough-evaluation-2-task-difficulty.md, "Yes"); the agreed theme record is unchanged until the evaluation theme closeout.
      - 2026-11-27: the opening's scoring sentence, the what-to-score section (its per-group reporting from evaluation/2 carried into the new Default), the what-to-score cost line, a tension holding the lost-requirements evidence moved from that Default, the process-score tension bounded to its study, and a note on prior project grades aligned with evaluation/3 per owner walkthrough (sources/owner/2026-11-27-walkthrough-evaluation-3-measurement-and-reporting.md, "Yes"); the agreed theme record is unchanged until the evaluation theme closeout.
      - 2026-11-27: the test-claim section's Default, Why (the hardcoding example now cites its own finding) and Changes when aligned with evaluation/4 per owner walkthrough (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md, "Agreed"); the agreed theme record is unchanged until the evaluation theme closeout.
      - 2026-11-27: the where-the-answers-come-from and trust-the-instrument sections' Default and Why, the opening's answers sentence (time-appropriate references, protecting only answers meant to be withheld), the instrument cost line's checks, the prior-grades notes aligned with evaluation/5 per owner walkthrough (sources/owner/2026-11-27-walkthrough-evaluation-5-reference-and-run-integrity.md, "Yes"); the agreed theme record is unchanged until the evaluation theme closeout.
      - 2026-11-27: the how-many-runs section's Default and Why, the repeats cost line, the cheap-evaluation tension and the prior-grades note aligned with evaluation/6 (the selection remedies include methods accounting for selection; small-N interval examples hold only where their assumptions do) per owner walkthrough (sources/owner/2026-11-27-walkthrough-evaluation-6-uncertainty-and-evidence.md, "Agreed"); the agreed theme record is unchanged until the evaluation theme closeout.
      - 2026-11-27: the credit-a-gain section's Default, Why and Changes when, the runs section's cost line, the ablation tension, the like-windows and joint-cuts trials and the projects gap line aligned with evaluation/7 per owner walkthrough (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md, "Yes"); the agreed theme record is unchanged until the evaluation theme closeout.
      - 2026-11-27: the handoffs tension's open production question replaced by a real-use tension aligned with evaluation/8, and the stopping tension shortened to fit, consistent with evaluation/6, per owner walkthrough (sources/owner/2026-11-27-walkthrough-evaluation-8-real-use-and-human-effort.md, "Agreed"); the agreed theme record is unchanged until the evaluation theme closeout.
      - 2026-11-27: the projects section's grades caveat broadened to every idea revised in this walkthrough (evaluation/7's cost and attribution changes included); no grade was rechecked.
      - 2026-11-27: a recovery-and-handoff item added to where being wrong costs most, aligned with evaluation/9 per owner walkthrough (sources/owner/2026-11-27-walkthrough-evaluation-9-recovery-and-handoff.md, "Yes"); the agreed theme record is unchanged until the evaluation theme closeout.
      - 2026-11-27 (evaluation closeout): the summary's credit sentence, trial 1 and its tension, the first-step and harness-swap tensions, and the projects readouts (marked prior assessments, not rechecked, with the missing-feature list as prior gaps) aligned with the approved evaluation decisions on the reviewer's full read; redundant caveats and the handoffs boundary sentence (explained by evaluation/9 and the neighbouring themes) removed to fit the caps. No new policy choice.
      - 2026-11-27 p: text changed since sign-off; back to proposed
      - 2026-11-27 p: signed off in the Atlas
