---
name: Each planted defect type must cite a real failure it reproduces
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Every mutation operator cites a real failure it reproduces, and a test enforces the citation, so the planted defects reflect real failure shapes.

## Sources
- notes/items/gh-egnaro9-evalmut.md: evalmut operators carry real_origin

## History
- 2026-11-16 b27: created from evalmut
