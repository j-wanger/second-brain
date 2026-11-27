# Evaluation theme: framing changes of 2026-11-26

Source: sources/owner/2026-11-26-walkthrough-evaluation-1-cases-and-checks.md (owner answer "Yes" on evaluation/1), for the opening's measuring sentence, the cases-and-checks section's heading, Default, Why and Changes when, the failure-reading cost line, trial 3 and two project grades (marked as prior assessments against the earlier text, not rechecked); sources/owner/2026-11-26-walkthrough-evaluation-2-task-difficulty.md (owner answer "Yes" on evaluation/2, applied 2026-11-27), for the what-to-score Default's per-group reporting, the difficulty tension and one cases-and-checks phrase shortened to fit the cap without change of meaning. The reviewer's working-draft findings are applied. Compared with themes/evaluation.md at da0191ad; each block's Before is an exact run of lines in that file and replacing them in order rebuilds the current file byte for byte (checked). The agreed theme record consumption/agreed.json theme:evaluation is unchanged and no live acceptance is created.

## Changes (8 blocks)
- Before:

      A score is a claim to check against the decision it carries. Read failed runs before building evaluators. Fix the answers before the run, out of the agent's reach, and test as broadly as the claim. Score what the system must do, per class, at the end of the run, with spread and cost beside it. Trust no number the grading code and run record have not earned. Credit a gain by adding parts one at a time.

  After:

      A score is a claim to check against the decision it carries. Build cases from requirements and read failures. Fix the answers before the run, out of the agent's reach, and test as broadly as the claim. Score what the system must do, per class, at the end of the run, with spread and cost beside it. Trust no number the grading code and run record have not earned. Credit a gain by adding parts one at a time.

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

  After:

      **Default:** Headline first: what the system must do, with what it must not do as a guard [[obligations-before-prohibitions]], reported per question, task class or needed task group, never one weighted composite [[no-weighted-composite-score]]. In a multi-turn run, judge what holds at the end [[score-final-state]], on the output the agent gives in real use, not a pick among offered options [[open-output-over-multiple-choice]]. Write down each score's definition: what is counted, unit, denominator, match rule, tool and version [[state-the-score-definition]]. Then add the diagnostics: check each demand given to the agent, not only whether the task passed [[score-each-demand]], since success can hide lost requirements [[compaction-loss-hidden-by-success]] (but see [[violations-flat-across-turns]]), and count correction rounds, not only the final pass [[count-feedback-rounds]]. Add, by system shape: grade a streaming decision as it stood then [[score-decisions-as-made]]; score memory at several points as facts are added, changed and aged out [[evaluate-memory-over-time]]; track code structure with a deterministic measure beside the pass rate [[passing-code-still-erodes]] [[agent-code-more-verbose-and-eroded]].

- Before:

      4. **Error analysis.** A wrong category builds a check for the wrong failure [[code-checks-from-unconfirmed-reports-flagged-correct-items]]; cheap to redo if caught before the check is built and acted on.

  After:

      4. **Reading failures.** A misread failure builds a check for the wrong thing [[code-checks-from-unconfirmed-reports-flagged-correct-items]]; cheap to redo if caught before the check is built and acted on.

- Before:

      3. **First-step labelling reliability.** Two independent labellers on the same failed traces, split by trace length, against a hypothesis-led rerun [[counterfactual-rerun-attribution]]. Low agreement on long traces would make the step label a short-trace default. Settles [[label-first-unrecoverable-step]] and fills the labelling-protocol gap [[measure-labeller-agreement]].

  After:

      3. **Diagnosis reliability.** On failed traces split by length, compare diagnoses with credible expected explanations, allowing several, disputed or unknown causes, with a controlled rerun where practical [[counterfactual-rerun-attribution]]. Poor long-trace reliability would limit consequential reliance on those labels, call for better evidence or keep them marked uncertain. Tests [[label-first-unrecoverable-step]] and the labelling-protocol gap [[measure-labeller-agreement]].

- Before:

      - Whether harness cues change behaviour enough to matter is unmeasured [[minimize-eval-to-production-gap]].

  After:

      - Whether harness cues change behaviour enough to matter is unmeasured [[minimize-eval-to-production-gap]].
      - Difficulty is assessed per task, agent and conditions: author labels and human time are provisional as agent difficulty until checked against outcomes, though human time still measures human effort [[check-difficulty-labels-against-outcomes]] [[human-time-is-a-chosen-difficulty-scale]], size proxies behave differently by setting [[understanding-not-editing-limits-agents]], and no universal decline with dependent steps is established [[success-decays-with-horizon]]; capped, refused and early failures stay visible as outcomes and show inherent difficulty only with supporting evidence [[task-hardness-by-spent-budget]], and tasks stay comparable for the question [[keep-eval-tasks-comparable-in-size]].

- Before:

      **second-brain.** `measure` meets [[no-weighted-composite-score]]. It is partial on [[obligations-before-prohibitions]] (none lines unjudged, recall unmeasured), [[small-gaps-need-intervals]] (no interval printed on any rate), [[cost-beside-accuracy]] (tokens recorded, not beside verdicts), [[record-harness-version]] (hashes recorded, batches not compared by version) and [[evaluate-memory-over-time]] (older decisions never re-judged). `planted-tests` meets [[small-n-needs-exact-intervals]], [[trivial-baseline-beside-skewed-scores]], [[plant-a-fault-to-run-the-recovery-path]] and [[planted-ground-truth]] (one labeller, one round, scoring rule written after the run); it is partial on [[holdout-matches-the-claim]]: no plant runs the whole current pipeline. `preregistered-batches` meets [[record-harness-version]] and is partial on [[preregister-runs-keep-failures]] (an unlisted logged source is not caught; open overwrites a manifest) and [[fork-state-per-stage]] (cross-lane merges stop one batch being reverted alone). `batch-verifier` meets [[separate-retrieval-from-use]]; `process-audits` meets [[error-analysis-before-evaluators]] but has a gap on [[compare-like-windows]]; `concept-atlas` meets [[score-final-state]]. `workflow-gates` is partial on [[no-weighted-composite-score]] (its stop rule pools wrong and missed); `govcheck` is partial on [[label-independent-of-compared-systems]] (its required set comes from stale features by the same orchestrator).

  After:

      **second-brain.** `measure` meets [[no-weighted-composite-score]]. It is partial on [[obligations-before-prohibitions]] (none lines unjudged, recall unmeasured), [[small-gaps-need-intervals]] (no interval printed on any rate), [[cost-beside-accuracy]] (tokens recorded, not beside verdicts), [[record-harness-version]] (hashes recorded, batches not compared by version) and [[evaluate-memory-over-time]] (older decisions never re-judged). `planted-tests` meets [[small-n-needs-exact-intervals]], [[trivial-baseline-beside-skewed-scores]], [[plant-a-fault-to-run-the-recovery-path]] and [[planted-ground-truth]] (one labeller, one round, scoring rule written after the run); it is partial on [[holdout-matches-the-claim]]: no plant runs the whole current pipeline. `preregistered-batches` meets [[record-harness-version]] and is partial on [[preregister-runs-keep-failures]] (an unlisted logged source is not caught; open overwrites a manifest) and [[fork-state-per-stage]] (cross-lane merges stop one batch being reverted alone). `batch-verifier` met [[separate-retrieval-from-use]] (a prior assessment against the earlier text, not rechecked); `process-audits` met [[error-analysis-before-evaluators]] (a prior assessment against the earlier text, not rechecked) but has a gap on [[compare-like-windows]]; `concept-atlas` meets [[score-final-state]]. `workflow-gates` is partial on [[no-weighted-composite-score]] (its stop rule pools wrong and missed); `govcheck` is partial on [[label-independent-of-compared-systems]] (its required set comes from stale features by the same orchestrator).

- Before:

      - 2026-11-18 p: signed off in the Atlas

  After:

      - 2026-11-18 p: signed off in the Atlas
      - 2026-11-26: opening's measuring sentence, the cases-and-checks section (renamed from what to read before measuring), the failure-reading cost line, trial 3, the fallout claim's scope and two prior project grades aligned with evaluation/1 per owner walkthrough (sources/owner/2026-11-26-walkthrough-evaluation-1-cases-and-checks.md, "Yes"); the agreed theme record is unchanged until the evaluation theme closeout.
      - 2026-11-27: the what-to-score Default's per-group reporting where needed, one cases-and-checks phrase shortened to fit the cap, and a difficulty tension aligned with evaluation/2 per owner walkthrough (sources/owner/2026-11-26-walkthrough-evaluation-2-task-difficulty.md, "Yes"); the agreed theme record is unchanged until the evaluation theme closeout.
