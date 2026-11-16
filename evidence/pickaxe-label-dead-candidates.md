---
name: Label dead-code candidates by the history of their last reference
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
Search history for each candidate's name (git log -S) and label it stale, recent or orphaned; orphaned, where a commit removed the last reference, is the strongest signal and names the commit whose intent to check.

## Sources
- notes/items/yunjeongiya-github-io-posts-035-en.md: the post's history phase; the note used it to find cuts that left orphans

## History
- 2026-11-16 b40: created from the dead-code slash-command post
