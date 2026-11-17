---
name: Label tests that pass at the start oracle-invalid; send unmatched findings to a person
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
When grading an agent eval, each oracle test must fail on the starting snapshot or it is reported oracle-invalid. Findings no expected defect matches are marked needs-human-judgement, never counted as false positives automatically.

## Sources
- sources/repos/KenSuh__open-agent-harness.md: src/oah/eval/grade.py and docs/eval.md (unmeasured)

## History
- 2026-11-17 b97: created from the open-agent-harness repo study
