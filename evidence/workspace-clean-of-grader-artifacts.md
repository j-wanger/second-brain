---
name: Check the agent's workspace holds no grader artifact before launch
aliases: [leftover test cache check]
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
Before launch, check that no grader artifact, such as a test-runner cache or added test files, exists in the agent's workspace, since leftover files can name the hidden tests.

## Sources
- notes/items/doi-org-10-5281-zenodo-23720889.md: proposed after the preprint found a leftover pytest cache naming the hidden failing tests

## History
- 2026-11-16 b7: created from the textbook-baselines preprint
