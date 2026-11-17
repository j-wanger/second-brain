---
name: A benchmark that drops test-file fixes rewards fixing code when the test was wrong
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
A repair benchmark dropped fixes that touch test files, but in production reviewers said the agent often should have fixed the test instead; a benchmark filtered that way cannot score that behaviour.

## Sources
- notes/items/arxiv-org-abs-2507-18755.md: 6 reviewer comments

## History
- 2026-11-16 b50: created from Meta's agentic program repair paper
