---
name: Plan only when the change is large
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Run a planning call only when change size warrants it, such as one file with 50 or more changed lines or 2 or more files totalling 100; the plan is one tool-less call whose checklist goes into the main prompt.

## Sources
- sources/repos/alibaba__open-code-review.md: task_template.json thresholds and template.go; unmeasured

## History
- 2026-11-17 b112: created from the open-code-review repo study
