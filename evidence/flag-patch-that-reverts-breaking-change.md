---
name: Flag a repair patch that mostly undoes the change that broke the test
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Check with code whether a repair patch mostly reverts the change that broke the test, a cheap deterministic guard against a shortcut fix.

## Sources
- notes/items/arxiv-org-abs-2507-18755.md: revert validator among the post-loop gates

## History
- 2026-11-16 b50: created from Meta's agentic program repair paper
