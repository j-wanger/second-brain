---
id: evaluation/1
theme: evaluation
question: What to read before measuring
status: proposed
ideas:
- error-analysis-before-evaluators
- label-first-unrecoverable-step
- separate-retrieval-from-use
---
**Default:** Start from real failed traces. Note each one's first error, group the notes into a few named categories and count them; fix plain bugs directly and build evaluators only for the categories that remain [[error-analysis-before-evaluators]]. For one failed run, label the earliest step it never recovers from, with one cause from a fixed list; recovered errors and later symptoms are not the cause [[label-first-unrecoverable-step]]. When a failure involves information, ask first whether the agent found it, then whether it used it [[separate-retrieval-from-use]].
**Why:** Checks built from unread or misread failures flag the wrong things [[code-checks-from-unconfirmed-reports-flagged-correct-items]]. Most action faults are fallout from earlier errors [[action-faults-mostly-fallout]], so a symptom labelled as the cause sends the fix to the wrong place.
**Changes when:** traces are long. Locating the step gets unreliable as traces grow [[attribution-falls-with-trace-length]], so a step label on a long trace is a hypothesis, not a finding; whether a rerun from that step settles it is open [[counterfactual-rerun-attribution]].

## History
- 2026-11-23: extracted verbatim from themes/evaluation.md section 1; ideas placed by the principles dry run (review/principles/)
