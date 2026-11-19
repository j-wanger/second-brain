---
name: Stop adding eval repeats on the quantity the decision uses
aliases: [early stopping of eval trials, precision stopping, curtailment]
kind: tradeoff
parent: small-gaps-need-intervals
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
  - {hub: wasted-model-calls, role: also}
relations:
---
Applied to cutting repeated eval trials: stop on what the result is used for. A score's precision and a comparison's outcome settle at different points, so a rule stopping on one can stop early or late for the other.

## Implementations
- notes/items/arxiv-org-abs-2608-14425.md: precision stopping per item and per model-task group cuts trials once a score's interval is narrow; the note selects by comparison, not absolute score, so it curtails a sign test instead
- notes/items/arxiv-org-abs-2608-14425.md: a Beta prior built from the observed rate narrows intervals on the data it conditions on and can stop on lucky streaks (unmeasured; the case to avoid)
- bound: notes/items/arxiv-org-abs-2608-14425.md: the rule needs exchangeable observations and shuffled item order; unshuffled, stopping correlates with item difficulty
- notes/items/icml-cc-virtual-2026-74528.md: the stop rule draws Monte Carlo intervals, so the same data can give slightly different stopping points, which hurts audit (unmeasured)
- bound: notes/items/icml-cc-virtual-2026-74528.md: savings scale with how much the planned budget over-samples; a small grid with binary scores leaves little to cut
- sources/repos/mohsenhariri__scorio.md: a sequential-evaluation library offers two stop rules: one on interval half-width for a score's precision, one stopping only when the leader's lower bound clears every competitor's upper bound for a ranking (unmeasured)
- sources/repos/openai__openai-agents-python.md: a runtime-probe skill sets repeats by what the result decides: repeat-3 to screen, warm-up plus repeat-10 for decision-grade latency or a release call (unmeasured)

## History
- 2026-11-17 b77: created from the Bayesian optimal-stopping paper, as a child of small-gaps-need-intervals: it adds when to stop adding repeats
- 2026-11-17 b77: refined with the ICML workshop poster note on the same paper; statement unchanged
- 2026-11-17 b79: stop-when-error-below-neighbour-gap (technique) attached from Fluid Benchmarking; statement unchanged
- 2026-11-18 f-b133: expand-runs-on-deviation (technique) attached, moved from the parent small-gaps-need-intervals (verifier b133, log 18339); statement unchanged
- 2026-11-18 b142: refined with the scorio repo study; statement unchanged
- 2026-11-18 f-b146: Implementations line from the OpenAI Agents SDK repo study, extraction item 35, which got no outcome in b146 (verifier b146, missed); statement unchanged
- 2026-11-18 c: sequential-test-trades-samples demoted to finding sequential-test-trades-samples, attached here ('A valid sequential stop rule ends early when the true effect is large... under no effect it runs longer than a fixed-N test' is a statistical result that bounds the savings of 'stop adding eval repeats on the quantity the decision uses'; it decides no choice of its own.)
- 2026-11-18 c: stop-losers-early demoted to technique stop-losers-early, attached here ('Stopping losers early for futility' is a specific stop rule for 'stop on what the result is used for' when the decision is which candidate changes to keep.)
