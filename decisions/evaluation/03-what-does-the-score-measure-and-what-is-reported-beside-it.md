---
id: evaluation/3
theme: evaluation
question: What does the score measure, and what is reported beside it?
principle: Make the headline score what the agent must achieve, judged on final state and open-ended output per task class; report diagnostics beside it, never instead of it.
check: 'Inspect the reported headline and its written definition. PASS: the headline is a rate of required outcomes judged on final state or open-ended output, reported per task class with no weighted composite, its definition (counted item, unit, denominator, match rule, tool, version) is written down, and at least one diagnostic is shown beside it. PARTIAL: the headline is outcome-based but pooled across classes, lacks a written definition, or has no diagnostic. GAP: the headline is a composite, a self-report, a multiple-choice score, or a diagnostic in place of outcomes.'
status: proposed
ideas:
- obligations-before-prohibitions
- no-weighted-composite-score
- score-final-state
- open-output-over-multiple-choice
- state-the-score-definition
- trivial-baseline-beside-skewed-scores
- score-decisions-as-made
- evaluate-memory-over-time
- score-each-demand
- count-feedback-rounds
- score-process-from-the-log
- passing-code-still-erodes
- pass-rate-hides-code-efficiency
- penalise-each-defect-once
loose:
- score-decisions-with-probabilities
from:
- evaluation/5
audit: passes
---
**Default:** Make the headline score what the agent must achieve, judged on final state and open-ended output per task class; report diagnostics beside it, never instead of it. Treat prohibitions as guards, not the headline, and never combine task classes into a weighted composite. Write each score's definition (what is counted, unit, denominator, match rule, tool and version; a multi-dimension rubric charges each defect to one dimension), with the always-majority-label score beside skewed rates. Diagnostics include per-demand compliance, correction rounds, process waste from the log, and code efficiency or erosion paired with a behavioural measure.
**Why:** A do-nothing agent scored on one benchmark because impossible tasks passed on unchanged state, and an average hides a change that helps one class and hurts another. A task can pass while specific demands are silently dropped, and a final pass hides costly back-and-forth and slow or eroding code.
**Changes when:** The system decides as a stream goes by: grade each decision as it stood then instead of the end state. The system keeps memory: score at several points as facts are added, changed and aged out. A diagnostic's ranking merely repeats the outcome ranking (as one process-defect ranking did): drop it for that comparison.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
