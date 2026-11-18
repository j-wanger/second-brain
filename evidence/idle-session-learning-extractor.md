---
name: A daemon mines idle sessions for learnings
kind: technique
attached_to:
  - {to: capture-now-organize-later, as: technique}
---
A daemon finds sessions idle for 300 s and launches at most 2 headless model runs of 15 turns that mine their transcripts, thinking blocks included, for learnings written to a store.

## Sources
- sources/repos/parcadei__Continuous-Claude-v3.md: memory_daemon.py and the memory-extractor agent; the runs skip permissions (unmeasured)

## History
- 2026-11-18 b148: created from the Continuous-Claude-v3 repo study
