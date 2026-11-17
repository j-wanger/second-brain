---
name: Measure reviewer noise by how each comment was answered
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Measure a reviewer's noise by sorting every comment by the response it got (fixed, wrong, intentional, doesn't matter) and by running it on known-clean changes.

## Sources
- notes/items/claude-dev-blog-solving-code-review-at-anthropic.md: first-party post; the post gives no false-positive rate

## History
- 2026-11-16 b43: created from the Claude Code team's code review post
