---
name: Compaction lowered task success and could raise token cost
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
Against never compacting, compaction lowered task success by 24.7-33.6 points. Without caching, compacted runs used 13-42% more input tokens; with cached prefixes, summary compaction still cost 19-35% more.

## Sources
- notes/items/neurips-cc-virtual-2026-176245.md: tau-bench retail and AppWorld; abstract only

## History
- 2026-11-16 b12: created from the instruction-survival compaction study
