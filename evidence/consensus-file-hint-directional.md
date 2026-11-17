---
name: A file-relevance hint from other models' views gave a non-significant gain
kind: finding
attached_to:
  - {to: give-the-located-target, as: evidence+}
---
Telling one model a file was relevant when 2+ other models had viewed it moved Pass@1 from 66.0% to 69.0% (McNemar p=0.08, n=500), though half the hints pointed at wrong files.

## Sources
- notes/items/arxiv-org-abs-2603-24631.md: Section 4.3; the authors call it directional; it needs extra model runs per task

## History
- 2026-11-16 b54: created from TRAJEVAL
