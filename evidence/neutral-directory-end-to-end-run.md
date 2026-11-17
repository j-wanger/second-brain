---
name: Run end-to-end agent tests from a neutral directory
kind: technique
attached_to:
  - {to: test-under-users-conditions, as: technique}
---
Launch the real agent host for end-to-end tests from a neutral directory, so it cannot borrow the repository's configuration, context or undeclared dependencies. The model's answer is only behaviour evidence; deterministic checks decide pass or fail.

## Sources
- sources/repos/QoderAI__better-harness.md: plugin end-to-end tests; pass decided by the local validator, artifact inspection and git status; unmeasured

## History
- 2026-11-17 b103: created from the better-harness repo study
