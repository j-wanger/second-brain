---
name: A check with missing inputs returns not-applicable, outside the denominator
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
A code check whose inputs are missing returns not_applicable instead of pass or fail, and that outcome is left out of pass-rate denominators.

## Sources
- notes/items/arize-com-resources-agent-evals-from-traces.md: Arize's tutorial, step 6; planned-denominator-strict-variant instead keeps every planned instance in the denominator and scores a missing answer as zero
- notes/items/gh-facebookresearch-swe-sweep.md: a grader or environment fault writes grader_failed and is dropped from both sides of the fraction, while a patch that fails to apply or build scores 0
- notes/items/arxiv-org-abs-2609-17959.md: at the next settled state the monitor decides in order whether the property applies, whether evidence suffices, and whether it was violated; only applicable cases report

## History
- 2026-11-16 b15: created from Arize's agent-evals tutorial
- 2026-11-16 b21: Sources line from SWE-sweep; statement unchanged
- 2026-11-17 b73: Sources line from the accessibility temporal-monitor paper
