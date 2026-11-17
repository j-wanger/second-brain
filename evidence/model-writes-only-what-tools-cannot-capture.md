---
name: The model writes memory only for what tool capture cannot record
kind: technique
attached_to:
  - {to: note-what-the-record-lacks, as: technique}
---
Capture reads, patches and test results automatically; give the model a memory-write tool only for semantic deltas tools cannot prove (decisions, observations, rejected hypotheses, constraints, open questions), called once per reasoning boundary, not per action.

## Sources
- sources/repos/Homy-Xu__MemTrace.md: src/memtrace/harness/memory_tools.py tool description (unmeasured)

## History
- 2026-11-17 b95: created from the MemTrace repo study
