---
name: Load the reviewer from the base branch, not the pull request
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Check out the base commit and load the review agent's prompt and skills from the target branch, so a pull request cannot rewrite its own reviewer.

## Sources
- notes/items/epho-io-blog-code-review-agent-in-ci.md: CI review workflow; a guard also skips fork pull requests so secrets stay out of outside code

## History
- 2026-11-17 b72: created from the epho CI review post
