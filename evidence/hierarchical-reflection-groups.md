---
name: Aggregate many reflections in groups, then reduce
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Aggregate many reflections hierarchically: duplicate each feedback record twice, shuffle, split into floor(sqrt n) groups, reflect once per group, then merge the group proposals in one reduce call; with fewer than 4 records, use one call.

## Sources
- sources/repos/gepa-ai__gepa.md: combee.py, duplication_factor 2; unmeasured here

## History
- 2026-11-17 b127: created from the GEPA repo study; the remedy the Combee post gives for large-reflection-batch-lossy
