---
name: Each change adds its own fragment; one step compiles them
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Parallel changes never write a shared compiled file: each adds its own uniquely named fragment (random hex, a counter on collision, no central allocator), and one step compiles them, failing on unparseable names and duplicate keys.

## Sources
- notes/items/gh-twisted-towncrier.md: create.py, find_fragments and build.py; the note proposes one ledger file per run named by run id (inferred)

## History
- 2026-11-16 b38: created from the towncrier study
