---
name: Task success stayed high while compaction lost requirements
kind: finding
attached_to:
  - {to: score-each-demand, as: evidence+}
---
Under compaction, task success stayed high while planted requirements were lost, so a harness watching task success never saw the loss.

## Sources
- notes/items/neurips-cc-virtual-2026-176245.md: a mechanical checker scored every planted requirement apart from task success

## History
- 2026-11-16 b12: created from the instruction-survival compaction study
