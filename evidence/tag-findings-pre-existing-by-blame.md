---
name: Tag review findings as pre-existing or introduced by blame
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Tag each review finding pre-existing or introduced by running blame against the change's base, so the author is not pushed to fix code outside the change.

## Sources
- notes/items/claude-dev-blog-solving-code-review-at-anthropic.md: the post tags findings Pre-existing; the blame rule is the note's proposal from the 59% figure

## History
- 2026-11-16 b43: created from the Claude Code team's code review post
