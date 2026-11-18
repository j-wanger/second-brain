---
type: run
id: check-content-rules
preregistered: true
tests: [deterministic-baseline-first, enforce-advice-at-action-points, feedback-names-the-failure]
feature: store-lint
artifacts: [scripts/rules.py, review/runs/rules-scan/]
status: done
---
## Question
Four kinds of error that verifiers kept finding (statements reworded during a refine with no cause in the source, findings with no measurement, items attached to an idea although no idea covers them, hedges dropped from evidence statements) can be checked by code. How common are they in the store, and how often is a code flag a real error?

## Design
scripts/rules.py runs four checks over all of log.jsonl and evidence/ (R1 to R4, defined in the script). R1 cannot use its rule on past lines (the reword_quote field is new), so the scan counts every statement change on a refine or partial line. Then an agent that wrote none of the code judges a random sample of 20 flags per rule (fewer if fewer exist) against the sources: is the flag a real error?

## Prediction
- R3 flags at least 1% of attach and refine lines.
- R2 flags at least 3% of findings, and at least half of its sampled flags are real.
- R4 flags at least 5% of evidence lines with a quote, and at least half of its sampled flags are real.
- At least 30% of sampled R1 statement changes have no cause in the source.
Wrong for a rule if its flag rate or its sampled precision falls below these.

## Results
Scan: scripts/rules.py --scan over 22,245 log lines and 3,801 findings (review/runs/rules-scan/result.json). Sampled flags judged by an agent that wrote none of the code, against the sources (review/runs/rules-scan/judged.jsonl).

| Rule | Flagged | Flag rate | Sampled flags that are real errors |
|---|---|---|---|
| R1 statement changed on refine | 84 | all statement changes | 0 of 20 |
| R2 finding with no number or count | 174 | 0.046 of findings | 2 of 20 |
| R3 attached although no idea covers it | 65 | 0.003 of attach and refine lines | 10 of 20 |
| R4 hedge in quote missing from statement | 705 | 0.061 of evidence lines | 0 of 20 |

- R1: every sampled statement change had a cause (the source narrowed or disputed the statement, or a verifier, the owner or counter-evidence forced it); most softened the statement.
- R2: 18 of 20 flagged findings report an observed outcome in words; the 2 real errors are bugs inferred by reading code nobody ran.
- R3: the 10 real errors attached an item to an idea it matches only by topic; later verifier passes had already moved or removed 9 of them.
- R4: the flagged words were mostly not hedges in context ("once" in time, "can" for a capability, "median" naming a tool's output).

Every prediction was wrong: R3's flag rate (0.003) fell below 0.01; R2's and R4's sampled precision (0.10 and 0.0) fell below one half; R1's share without cause (0.0) fell below 0.30.

## Why the rules were built
The four rules came from verifier reports on a copy of batch b150 in exp-verifier-subtle. Reworded statements and techniques stored as findings in those reports were planted errors, not production ones; they were read as production errors without checking the answer key. Of the errors the verifiers reported there, only the attachments despite a "no idea covers" gap (3 lines) and one misstated median were production errors.

## Limits
20 flags per rule, one judging agent. R1 cannot be scored on past lines as the rule is written (no past line carries reword_quote); the sample measures whether past statement changes lacked a cause.

## For each idea
- deterministic-baseline-first: limits: three of four code checks written from verifier reports flagged mostly correct items (precision 0.0 to 0.10); a deterministic check is only as good as the failure it was written against.
- enforce-advice-at-action-points: supports: the one rule that matched a real, recurring error (R3) is now enforced where the item is written, as the hold action.
- feedback-names-the-failure: no decision.
