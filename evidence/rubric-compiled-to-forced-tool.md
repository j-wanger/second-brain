---
name: Compile a judge rubric into one forced tool call
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Compile a judge's rubric into one tool the model must call: each feature becomes a required typed field (a boolean or enum label) plus a required rationale field, a brief evidence quote of at most 25 words.

## Sources
- sources/repos/OpenHands__critic-rubrics.md: base.py marks every field required; prediction.py emits a detected and a rationale field per feature; unmeasured

## History
- 2026-11-17 b101: created from the critic-rubrics repo
