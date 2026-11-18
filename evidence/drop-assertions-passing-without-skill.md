---
name: Drop eval assertions that pass with and without the added instructions
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Run each test case with and without the added instructions (or with the previous version), each from a clean context, record tokens and duration beside pass rate, and drop assertions that pass in both, since they inflate the with-instructions rate.

## Sources
- sources/repos/agentskills__agentskills.md: Agent Skills evaluating-skills guide (unmeasured)

## History
- 2026-11-17 b111: created from the Agent Skills repo study
