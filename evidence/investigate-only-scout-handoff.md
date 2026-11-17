---
name: An investigate-only scout hands off ranked files, a repro and dead ends
kind: technique
attached_to:
  - {to: fan-out-only-for-separable-work, as: technique}
---
A cheap scout told to investigate only, never fix, locates files, produces a failing reproduction and stops, handing off about 4 KB in three tagged blocks: ranked files, the reproduction (command, reproduced flag, output) and dead ends.

## Sources
- notes/items/arxiv-org-abs-2608-04804.md: Scrouting system_prompt.txt and handoff.schema.json; a 7B searcher with a 40-turn budget

## History
- 2026-11-16 b51: created from Scrouting
