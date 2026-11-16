---
name: Make clean and noisy versions of the same input
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
aliases: [paired noise variant, clean vs noisy regeneration]
---
The ingredient is input noise: build a clean and a noisy version from the same underlying content, so the pair differs only in noise.

## Sources
- notes/items/arxiv-org-abs-2603-23231.md: PERMA samples one of five noise types per session and regenerates a clean twin from the same events

## History
- 2026-11-15 b2: created from PERMA as a child of ablation-ladder
- 2026-11-16 s2: moved from concepts/ to evidence/ as a technique attached to ablation-ladder (hub review v2, signed off); hub links and concept relations dropped
