---
name: Hand-check tasks with low repeat success for ambiguity
kind: technique
attached_to:
  - {to: report-repeat-success, as: technique}
  - {to: measure-checker-on-a-panel, as: technique}
---
Run each task many times; check tasks with zero or low success by hand for ambiguous instructions and rewrite them so only one end state is correct. Task ambiguity can look like agent inconsistency.

## Sources
- notes/items/arxiv-org-abs-2406-12045.md: tau-bench Stage III ran each retail task 40+ times with gpt-4-turbo before rewriting ambiguous tasks

## History
- 2026-11-16 b13: created from tau-bench
