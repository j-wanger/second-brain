---
name: Scripts read the large logs; the agent reads a small table
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
Have scripts read large session logs and hand the agent only a small summary table, such as 2 MB of logs reduced to a 600-byte table.

## Sources
- notes/items/gh-nicobailon-skill-diet.md: references/adapter.md

## History
- 2026-11-16 b37: created from skill-diet
- 2026-11-19 b169: moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (consolidation): member of the new idea reduce-bulky-input-before-the-model-reads-it
