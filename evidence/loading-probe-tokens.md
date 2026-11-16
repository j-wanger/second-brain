---
name: Probe what the agent actually loaded with planted tokens
aliases: [reach probe, head and tail tokens]
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Plant head and tail tokens in each guidance file and ask the agent which it sees, from the root, each subfolder and after a read. Label each file loaded, truncated, fetched or not loaded instead of trusting documented loading rules.

## Sources
- notes/items/gh-intel-dokimi.md: dokimi's reach probe in a skeleton workspace

## History
- 2026-11-16 b8: created from dokimi
