---
name: Cap concurrent agent runs per pool, with a FIFO queue
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Admit agent runs through concurrency caps held by the host, per global, harness, provider and model, with a FIFO queue for runs over a cap.

## Sources
- notes/items/gh-electric-dragon-80000v-pi-cowboy.md: src/concurrency-pools.ts

## History
- 2026-11-16 b45: created from the pi-cowboy study
