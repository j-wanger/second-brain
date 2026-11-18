---
name: Grade a diagnosis against required signals and forbidden claims, with a confident-error rate
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Grade a failure diagnosis deterministically: required signals, valid quotes from the log, and forbidden claims, and report the confident-error rate as its own number.

## Sources
- notes/items/arxiv-org-abs-2605-28876.md: LogDx-CI section 3.2 evaluator; ground truth drafted by an LLM and checked by one author
- sources/repos/eyuansu62__LogDx.md: evaluate_diagnosis.py checks each quote as a substring of the context the model saw; confidence of 0.70 or more with a forbidden claim or low match costs 0.25

## History
- 2026-11-17 b84: created from LogDx-CI
- 2026-11-17 b124: Sources line from the LogDx repo study
