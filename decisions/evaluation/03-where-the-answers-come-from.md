---
id: evaluation/3
theme: evaluation
question: Where the answers come from
status: proposed
ideas:
- label-independent-of-compared-systems
- measure-labeller-agreement
- pin-live-answers-in-time
- planted-ground-truth
- surrogate-scores-cut-eval-labels
---
**Default:** Fix answers before the run. Plant known items at labelled places in realistic filler, so finding them and the final answer both score exactly [[planted-ground-truth]]; model judges could not tell injected bugs from historical ones [[injected-bugs-pass-as-historical]]. Label the items a task needed, independent of any system being compared [[label-independent-of-compared-systems]] (producer bias was small in one mutant study [[mutant-generator-swap-barely-moved]]). Pin answers from live sources with a cutoff, snapshot or immutable IDs [[pin-live-answers-in-time]]. Where people label, have several label an overlapping sample and read a judge's agreement against theirs [[measure-labeller-agreement]].
**Why:** Labels drawn from one system's output favour it: what only the others find scores as wrong [[pooled-labels-favour-lexical]].
**Changes when:** the claim is about real failures. A rule with no false alarms on planted controls held for only about half its flags on real runs [[planted-flags-held-half-on-real-runs]]: a planted score shows controlled performance, not real-case precision.

## History
- 2026-11-23: extracted verbatim from themes/evaluation.md section 3; ideas placed by the principles dry run (review/principles/)
