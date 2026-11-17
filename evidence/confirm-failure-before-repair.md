---
name: Rerun a failing test to confirm it still fails before a repair agent starts
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Before starting a repair agent on a reported test failure, rerun the test to confirm it still fails, so flaky or already-fixed tests never reach the agent.

## Sources
- notes/items/arxiv-org-abs-2507-18755.md: the authors' deterministic fix after reviewer feedback

## History
- 2026-11-16 b50: created from Meta's agentic program repair paper
