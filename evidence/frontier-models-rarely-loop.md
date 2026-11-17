---
name: Frontier models rarely looped where a small model often did
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
Frontier models rarely looped: 1.8% of runs had a same-command streak over 10 steps, against 31% for a fine-tuned 7B model before loop shaping.

## Sources
- notes/items/arxiv-org-abs-2602-22124.md: SWE-Protege section 4.1

## History
- 2026-11-17 b74: created from SWE-Protege
