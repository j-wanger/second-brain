---
id: evaluation/2
theme: evaluation
question: What to score
status: proposed
ideas:
- count-feedback-rounds
- evaluate-memory-over-time
- judge-run-monitors-within-task
- no-weighted-composite-score
- obligations-before-prohibitions
- open-output-over-multiple-choice
- pass-rate-hides-code-efficiency
- passing-code-still-erodes
- penalise-each-defect-once
- score-decisions-as-made
- score-decisions-with-probabilities
- score-each-demand
- score-final-state
- score-process-from-the-log
- score-resumption-after-handoff
- state-the-score-definition
- trivial-baseline-beside-skewed-scores
---
**Default:** Headline first: what the system must do, with what it must not do as a guard [[obligations-before-prohibitions]], reported per question or task class, never one weighted composite [[no-weighted-composite-score]]. In a multi-turn run, judge what holds at the end [[score-final-state]], on the output the agent gives in real use, not a pick among offered options [[open-output-over-multiple-choice]]. Write down each score's definition: what is counted, unit, denominator, match rule, tool and version [[state-the-score-definition]]. Then add the diagnostics: check each demand given to the agent, not only whether the task passed [[score-each-demand]], since success can hide lost requirements [[compaction-loss-hidden-by-success]] (but see [[violations-flat-across-turns]]), and count correction rounds, not only the final pass [[count-feedback-rounds]]. Add, by system shape: grade a streaming decision as it stood then [[score-decisions-as-made]]; score memory at several points as facts are added, changed and aged out [[evaluate-memory-over-time]]; track code structure with a deterministic measure beside the pass rate [[passing-code-still-erodes]] [[agent-code-more-verbose-and-eroded]].
**Why:** A do-nothing agent scored points on one benchmark, because impossible tasks passed on unchanged state [[do-nothing-agent-scored-38]], and an average hides a change that helps one class and hurts another [[aggregate-hides-opposite-type-effects]].
**Changes when:** one label dominates. A raw rate then misleads; print the trivial answer's score beside every rate [[trivial-baseline-beside-skewed-scores]].

## History
- 2026-11-23: extracted verbatim from themes/evaluation.md section 2; ideas placed by the principles dry run (review/principles/)
