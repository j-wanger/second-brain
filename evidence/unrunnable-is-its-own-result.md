---
name: A test that cannot run is unrunnable, never a pass
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
When a test's runtime is missing, report the test as unrunnable, a result of its own, never as a pass; exactly one run-contract line is allowed per run.

## Sources
- notes/items/gh-nirecom-agents.md: docs/architecture/claude-code/test-result-contract.md

## History
- 2026-11-16 b37: created from nirecom agents
