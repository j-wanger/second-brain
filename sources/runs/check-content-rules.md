---
type: run
id: check-content-rules
preregistered: true
tests: [deterministic-baseline-first, enforce-advice-at-action-points, feedback-names-the-failure]
feature: store-lint
artifacts: [scripts/rules.py, review/runs/rules-scan/]
status: planned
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
