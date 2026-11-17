---
name: Block review comments that resemble a team's past downvoted ones
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Per team, embed past review comments developers addressed or upvoted and ones they downvoted. Block a new comment above a similarity threshold to at least 3 distinct downvoted ones; pass it if it matches 3 upvoted, neither, or both.

## Sources
- notes/items/greptile-com-blog-make-llms-shut-up.md: Greptile's final attempt; the threshold value is not given; security and logic issues are never suppressed, per current docs

## History
- 2026-11-17 b83: created from Greptile's post on cutting reviewer nits
