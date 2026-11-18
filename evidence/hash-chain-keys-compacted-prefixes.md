---
name: Key compacted prefixes by a hash chain that skips volatile fields
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Key a store of compacted prefixes by a hash chain over canonicalized messages that leaves out volatile fields such as cache_control and thinking signatures. Each request substitutes the longest matching original prefix, taking head bytes from the current request.

## Sources
- sources/repos/nguyenvuthientrang__cliffcompaction.md: hashing.py, store.py, dialects/anthropic.py

## History
- 2026-11-18 b144: created from the CliffCompaction repo
