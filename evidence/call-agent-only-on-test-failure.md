---
name: Run the tests first; call the agent only on their failure output
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Before invoking the agent on a file, run its test file; call the agent only if tests fail, with the failure output as its message, and cap its reflection rounds (default 3).

## Sources
- sources/repos/commit-0__commit0.md: agents.py test_first mode with aider max_reflections; unmeasured in the repo

## History
- 2026-11-17 b120: created from the Commit0 repo study
