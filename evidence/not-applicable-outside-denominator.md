---
name: A check with missing inputs returns not-applicable, outside the denominator
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
A code check whose inputs are missing returns not_applicable instead of pass or fail, and that outcome is left out of pass-rate denominators.

## Sources
- notes/items/arize-com-resources-agent-evals-from-traces.md: Arize's tutorial, step 6; planned-denominator-strict-variant instead keeps every planned instance in the denominator and scores a missing answer as zero

## History
- 2026-11-16 b15: created from Arize's agent-evals tutorial
