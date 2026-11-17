---
name: Mask hidden grading tests inside the agent's workspace
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
When the grading tests must stay in the agent's workspace, remove read permission from every test file and strip inline test modules from source, so the agent cannot read the expected behaviour.

## Sources
- sources/repos/DeepCommit-ai__SWE-Milestone.md: harness/e2e/test_masking.py, chmod 000 and Rust inline test removal

## History
- 2026-11-17 b91: created from the SWE-Milestone repository
