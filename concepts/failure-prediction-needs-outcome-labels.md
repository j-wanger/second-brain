---
status: dropped
dropped_why: "verifier b75 (log 11546): generalized from one paper, compared unlike metrics, and the monitor is not label-free; findings kept on trivial-baseline-beside-skewed-scores, judge-run-monitors-within-task and deterministic-baseline-first"
name: Predicting run failure from traces needs outcome labels
aliases: [trace failure prediction, label-free run monitor, automaton monitor]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: trivial-baseline-beside-skewed-scores, type: supports, why: "a label-free monitor's precision looks high where most runs fail; lift over flagging every run shows it adds nothing"}
  - {to: judge-run-monitors-within-task, type: overlaps, why: "shared: a run-success monitor's score must be read against a base rate; differs: this one is about where a monitor's predictive power comes from"}
---
Predicting from a trace whether an agent run will fail works far better with a classifier trained on outcome labels than with label-free rules such as cycle or stuck counts, which can do no better than flagging every run.

## Implementations
- notes/items/arxiv-org-abs-2608-23670.md: the paper's headline failure AUROC comes from a trained gradient-boosted classifier; its model-free online monitor is the weak result

## History
- 2026-11-17 b75: created from the agent-trace automata paper; no idea covered where a run-failure predictor's power comes from
- 2026-11-17 f-b75: dropped (verifier b75, log 11546): the statement generalized from one paper, compared a pooled classifier AUROC with monitor precision lift, and the monitor's thresholds come from labelled traces; its findings and technique moved
