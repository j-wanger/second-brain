---
name: A second agent reviews the diff in a fresh context before the pull request
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Before a pull request opens, a second agent reviews the diff in a fresh context, apart from the agent that wrote it.

## Sources
- notes/items/claude-dev-blog-solving-code-review-at-anthropic.md: first-party post; no measurement of this step alone

## History
- 2026-11-16 b43: created from the Claude Code team's code review post
