---
name: "Judge a run-success monitor for the decision it serves"
aliases: [within-task AUC, pooled AUC measures difficulty]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: cost-beside-accuracy, type: supports, why: "both demand a simple baseline: here a per-task base rate and matched random choice"}
  - {to: spend-before-the-run, type: supports, why: "a monitor that only sees difficulty cannot pick which run to stop"}
---
Judge a run-success monitor against its intended use and simple alternatives. To choose among attempts at one task, judge it within that task against a per-task base rate; a pooled score can mostly reflect task difficulty, as in one study.

## Implementations
- notes/items/arxiv-org-abs-2610-35971.md: compares pooled and within-task AUC for count, embedding, logistic and fine-tuned monitors on 147,002 recorded coding-agent traces, with cluster bootstrap and permutation controls
- notes/items/arxiv-org-abs-2511-00197.md: run length is confounded with task difficulty, since harder issues give both longer runs and more failures; the study reports no test, no per-task pairing and no prediction accuracy (the case to avoid)
- notes/items/arxiv-org-abs-2608-23670.md: a classifier trained on outcome labels predicts run failure from trace-automaton features at a pooled AUROC of 0.94 (tau2 telecom) and about 0.80 (SWE-agent), with no within-task score, so part may be task difficulty (the case to avoid)
- sources/repos/xz-Sean__cli_trajectory_analysis.md: each prefix is labelled by whether lock-in has happened yet, so early cuts of a failing run count as not yet failed, and false alarms on early prefixes of successful runs check for difficulty leakage (unmeasured)

## History
- 2026-11-16 b10: created from the continue-or-restart paper; no idea covered how to score a run-success predictor
- 2026-11-17 f-b66: undo-prediction-at-chance detached (verifier b66, log 10287); statement unchanged
- 2026-11-17 b74: refined with the trajectory study (2511.00197); failed-runs-longer-pooled attached; statement unchanged
- 2026-11-17 f-b75: labelled-trace-classifier-predicted-failure attached (verifier b75, log 11546): a pooled AUROC from the agent-trace automata paper, read against this idea; statement unchanged
- 2026-11-17 f-fix-b79: labelled-trace-classifier-predicted-failure detached and recorded as the case to avoid (verifier fix-b79, logs 12549, 12550): a pooled score is what this idea warns about; statement unchanged
- 2026-11-18 b158: overlaps relation to length-match-before-ranking-monitors added; statement unchanged
- 2026-11-18 b164: Implementations line from the Failure as a Process replication package; statement unchanged
- 2026-11-18 c: length-match-before-ranking-monitors demoted to technique length-match-before-ranking-monitors, attached here ('Compare monitors on length-matched runs' is a second confound control in the choice decided by 'judged on runs of the same task, against a per-task base rate'.)
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-idea-rewordings-2026-11-27.md); READ record (2026-11-16T21:07:42.484Z) unchanged; Atlas recording at the evaluation theme closeout.
