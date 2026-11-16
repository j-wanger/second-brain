---
name: One retry with test output added a median 29 points
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
  - {to: count-feedback-rounds, as: evidence+}
---
Across 69 coding-benchmark leaderboard rows, one retry with the failing test output added a median of 29 points, and 58% of final passes came on try 2.

## Sources
- notes/items/aider-chat-docs-usage-lint-test-html.md: computed by the note from aider's polyglot leaderboard; the model never sees the test files on try 1, so the retry also reveals the spec and overstates the gain

## History
- 2026-11-16 b12: created from aider's lint and test loop
