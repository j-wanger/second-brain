---
name: Quantise the clock in a per-turn memory card so it stays byte-stable
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Render a small memory card into the system prompt each turn, not history, as a pure function of stored state. Quantise any clock input, such as into 5-minute buckets, so one state gives one byte string.

## Sources
- sources/repos/icyaaaww__dsh-soul.md: 600-byte card recomputed from the graph each turn; outside history, so compaction cannot erase it; empty graph gives an empty string

## History
- 2026-11-17 b132: created from the dsh-soul repository
