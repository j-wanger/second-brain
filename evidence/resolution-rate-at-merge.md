---
name: Score a review bot by how many flagged bugs were resolved at merge
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Score a review bot by resolution rate: at merge, a model judges whether the author resolved each flagged bug in the final code, and the rate is resolved over flagged.

## Sources
- notes/items/cursor-com-blog-building-bugbot.md: the LLM judge was spot-checked with PR authors and right on "nearly all", with no count or error rate

## History
- 2026-11-16 b34: created from the Bugbot post
