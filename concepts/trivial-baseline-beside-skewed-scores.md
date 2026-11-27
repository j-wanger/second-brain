---
name: "Show a trivial baseline and the misses beside skewed scores"
aliases: [majority-class baseline, all-positive baseline]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: deterministic-baseline-first, type: supports, why: "the trivial rule is the first baseline a model step must beat"}
---
When one label dominates, a classifier can score high accuracy or F1 by always giving it. Show a suitable trivial baseline and the consequential misses and false alarms beside such rates.

## Implementations
- notes/items/arxiv-org-abs-2602-05465.md: a flaky-test study prints all-flaky and random baselines beside each model's score, and reports MCC
- notes/items/arxiv-org-abs-2505-20411.md: SWE-rebench reports a labeller's test-patch correctness at 67% accuracy with no majority-class baseline; the note calls it near chance on a skewed split (the case to avoid)

## History
- 2026-11-16 b12: created from the LLM flaky-test classification study; no idea names the trivial predictor on skewed data (cost-beside-accuracy's baselines are budget-matched systems)
- 2026-11-16 b16: refined with SWE-rebench; statement unchanged
- 2026-11-16 b18: random-policy-difficulty-check (technique) attached from System1-Arena; statement unchanged
- 2026-11-16 b20: refined with the Chromium execution-failure flakiness paper; precise-flake-classifier-missed-faults (evidence+) attached; statement unchanged
- 2026-11-16 f-b20: Chromium flakiness Implementations line removed (verifier b20, log 2390: it duplicated precise-flake-classifier-missed-faults and the paper prints no trivial baseline); report-rare-class-miss-rate (technique) attached; statement unchanged
- 2026-11-17 f-b65: flake-history-rule-matched-classifier detached, moved to deterministic-baseline-first (verifier b65, log 10000); statement unchanged
- 2026-11-17 b75: evidence attached from the agent-trace automata paper; statement unchanged
- 2026-11-17 f-b75: relation to failure-prediction-needs-outcome-labels removed; that idea was dropped (verifier b75, log 11546); statement unchanged
- 2026-11-27 p: owner accepted proposal trivial-baseline-beside-skewed-scores@evaluation-walkthrough-2026-11-27; statement replaced
- 2026-11-27 evaluation closeout: display name revised per evaluation/3 (sources/owner/2026-11-27-walkthrough-evaluation-3-measurement-and-reporting.md; review/evaluation-3-idea-rewordings-2026-11-27.md) after the accepted rewording was pulled.
