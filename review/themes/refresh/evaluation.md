# Changes since the reading was written (c803032d), theme evaluation

## New ideas in this theme
- [[compare-within-one-judge]] Model judges agree more on which condition is better than on score levels. Compare conditions under one fixed judge, never levels across judges, and re-score a headline gain under a second judge before trusting its size.
- [[measure-labeller-agreement]] Human labels used as ground truth can be noisy: have more than one person label an overlapping sample independently, report their agreement, and read any judge's agreement with people against it.
- [[plan-benchmark-retirement]] A fixed benchmark wears out with age: its top systems converge within its noise and its items leak into training data. Write refresh and retirement criteria when building it, date its items, and refresh or retire it when they trigger.
- [[separate-environment-faults]] Before counting a failure against the agent, check that its environment could run the task. Label each failure as environment or agent fault and report environment faults apart; a broken setup otherwise scores as agent failure.
- [[state-the-score-definition]] Before reporting or comparing a score, write down its definition: what is counted, the counting unit, the denominator, the match rule and the scoring tool and version. Numbers computed under different definitions are not comparable.
- [[task-instruction-matches-hidden-tests]] Before scoring agents on a task, check its instruction against its hidden tests: every behaviour and interface the tests check is stated, and every stated requirement is tested. Repair or drop mismatched tasks, or failures measure guessing, not skill.
- [[verify-arm-isolation]] Before comparing experiment arms, verify from the trajectories that each arm received only the context it was meant to have, such as no aid reachable from the baseline, and fail or rerun contaminated trials.

## Cited ideas no longer live

## Cited ideas whose attached evidence changed (+ added, - removed; findings and techniques)
- [[ablation-ladder]]: 2 added, 3 removed: +fenced-drafts-scored-as-logic-failures (evidence+); +skill-gains-depended-on-backbone (mixed); -scan-baseline-for-skill-markers (technique); -skill-gains-depended-on-backbone (evidence+); -skill-gains-depended-on-backbone (evidence-)
- [[attribute-by-run-boundary]]: 1 added, 2 removed: +layer-coding-agreed-but-often-undetermined (mixed); -layer-coding-agreed-but-often-undetermined (evidence+); -layer-coding-agreed-but-often-undetermined (evidence-)
- [[check-the-scoring-instrument]]: 0 added, 73 removed: -audit-items-by-fitted-parameters (technique); -audit-loop-exits-from-ledger (technique); -bootstrap-rank-stability-biased (evidence+); -callable-definition-swings-erosion (evidence+); -canary-isolation-calibration (technique); -contaminated-run-made-the-gap (evidence+); -contamination-evidence-tiers (technique); -contextcov-headline-circular (evidence+); -coverage-scoring-for-reviewers (technique); -dedup-candidates-before-judging (technique); -dedupe-assertions-by-ast (technique); -default-context-window-starved-agent (evidence+); -delete-and-resume-shift-test (technique); -documented-compression-disabled-in-code (evidence+); -done-signal-never-read (evidence+)
- [[close-easier-paths-to-the-goal]]: 4 added, 0 removed: +first-timed-run-cut-caching-hacks (evidence+); +forgive-reversed-exploit (technique); +hack-confirmed-by-dependency-evidence (technique); +hack-suspicion-crossed-with-reward (technique)
- [[cost-beside-accuracy]]: 1 added, 18 removed: +first-call-cache-hits-varied-by-concurrency (evidence-); -advisory-selection-before-promotion (technique); -compression-lengthened-the-run (evidence+); -deletion-skill-over-deleted (evidence+); -dynamic-selection-time-vs-run-all (evidence+); -local-selection-orders-ci-decides (technique); -multi-agent-15x-chat-tokens (evidence+); -nearby-dependency-test-selection (evidence+); -no-hint-cases-for-model-downgrade (technique); -quick-suite-always-slow-tiers-by-path (technique); -reorder-before-deselect (technique); -reverse-dependency-test-selection (technique); -select-before-merge-revert-after (technique); -select-cases-by-changed-rules (technique); -selection-caught-all-saved-little (evidence+); -selection-halved-cost-at-high-recall (evidence+)
- [[error-analysis-before-evaluators]]: 1 added, 0 removed: +code-checks-from-unconfirmed-reports-flagged-correct-items (evidence+)
- [[failures-correlate-across-models]]: 1 added, 0 removed: +frontier-solves-nest (evidence+)
- [[freeze-memory-before-scoring]]: 1 added, 0 removed: +judge-only-rubric-skills (technique)
- [[judge-eval-by-signal-to-noise]]: 1 added, 1 removed: +per-item-catch-statistics (technique); -time-to-saturation-over-submissions (technique)
- [[judge-part-changes-by-whole-run]]: 3 added, 1 removed: +bounded-review-steps-cap-step-not-total (evidence+); +compression-lengthened-the-run (evidence+); +skipped-waste-saved-its-reasoning-too (mixed); -skipped-waste-saved-its-reasoning-too (evidence+)
- [[label-independent-of-compared-systems]]: 2 added, 0 removed: +judged-false-positives-often-real (evidence+); +oracle-method-beat-agents-on-own-metric (evidence+)
- [[many-comparisons-inflate-the-best]]: 1 added, 0 removed: +placebo-arm (technique)
- [[no-weighted-composite-score]]: 1 added, 0 removed: +judges-weakest-on-owner-field (evidence+)
- [[passing-code-still-erodes]]: 2 added, 4 removed: +ai-commits-net-issue-balance (mixed); +file-split-cuts-naive-reads-only (mixed); -ai-commits-net-issue-balance (evidence+); -ai-commits-net-issue-balance (evidence-); -file-split-cuts-naive-reads-only (evidence+); -file-split-cuts-naive-reads-only (evidence-)
- [[preregister-runs-keep-failures]]: 2 added, 2 removed: +hacks-in-failing-runs (mixed); +unparsed-review-scores-as-failure (technique); -hacks-in-failing-runs (evidence+); -hacks-in-failing-runs (evidence-)
- [[record-harness-version]]: 8 added, 0 removed: +evolved-skill-claimed-gains (evidence+); +few-annotations-prompt-optimization-gain (evidence+); +optimized-small-model-passed-large (evidence+); +reflective-evolution-aime-one-task-gain (evidence+); +searched-designs-beat-hand-designs (evidence+); +system-prompt-only-aime-gain (evidence+); +whole-agent-evolution-arc-gain (evidence+); +workflow-search-beat-manual (evidence+)
- [[score-each-demand]]: 0 added, 3 removed: -patch-spec-only-where-at-fault (technique); -spec-and-tests-cover-each-other (technique); -write-spec-from-hidden-tests (technique)
- [[score-process-from-the-log]]: 4 added, 2 removed: +count-redo-reads-after-compaction (technique); +judge-excused-retry-loops (evidence-); +local-defects-detect-structural-weak (mixed); +mid-task-compaction-by-tool-overlap (technique); -local-defects-detect-structural-weak (evidence+); -local-defects-detect-structural-weak (evidence-)
- [[separate-retrieval-from-use]]: 3 added, 0 removed: +skill-firing-depends-on-task-shape (evidence+); +skill-invocation-46-to-99-percent (evidence+); +skills-uninvoked-despite-prompt (evidence+)
- [[small-gaps-need-intervals]]: 1 added, 7 removed: +agreement-sets-paired-power (mixed); -agreement-sets-paired-power (evidence+); -agreement-sets-paired-power (evidence-); -frontier-solves-nest (evidence+); -placebo-arm (technique); -reachable-task-narrowing-false-accept (evidence+); -review-runs-share-few-issues (evidence+); -rule-of-three-accuracy (evidence+)
- [[stop-repeats-on-the-decision]]: 1 added, 2 removed: +betting-test-needs-more-wins (mixed); -betting-test-needs-more-wins (evidence+); -betting-test-needs-more-wins (evidence-)
- [[trivial-baseline-beside-skewed-scores]]: 1 added, 0 removed: +do-nothing-agent-scored-38 (evidence+)

## Ideas of this theme not cited (signed ones must be cited)
- [[anchors-separate-judge-drift]]
- [[bad-runs-become-regression-cases]]
- [[compare-within-one-judge]]
- [[human-time-is-a-chosen-difficulty-scale]]
- [[keep-eval-tasks-comparable-in-size]]
- [[measure-labeller-agreement]]
- [[measure-oversight-in-deployment]]
- [[measure-tool-benefit-not-perceived]]
- [[pass-rate-hides-code-efficiency]]
- [[penalise-each-defect-once]]
- [[plan-benchmark-retirement]]
- [[pretraining-familiarity-need-not-help]]
- [[score-decisions-with-probabilities]]
- [[score-resumption-after-handoff]]
- [[score-under-meaning-preserving-changes]]
- [[separate-environment-faults]]
- [[simulated-attackers-pass-when-goal-fails]]
- [[state-the-score-definition]]
- [[surrogate-scores-cut-eval-labels]]
- [[task-hardness-by-spent-budget]]
- [[task-instruction-matches-hidden-tests]]
- [[understanding-not-editing-limits-agents]]
- [[verify-arm-isolation]]
