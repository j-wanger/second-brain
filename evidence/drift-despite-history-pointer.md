---
name: An agent drifted after compaction with a history pointer in context
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
After compaction, a coding agent drifted off its priority although a pointer to the full transcript sat in its context.

## Sources
- notes/items/cursor-com-blog-dynamic-context-discovery.md: one observed compacted transcript; unmeasured

## History
- 2026-11-16 b59: created from Cursor's dynamic context discovery post
- 2026-11-19 b169: moved from keep-loaded-context-small to persist-state-before-context-loss (consolidation): a pointer to the transcript did not carry the priority across compaction; what must be kept has to be written
