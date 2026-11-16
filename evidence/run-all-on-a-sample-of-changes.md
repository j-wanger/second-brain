---
name: Measure a test selection's misses by running everything on a sample
kind: technique
attached_to:
  - {to: label-independent-of-compared-systems, as: technique}
---
On a sample of changes (about a quarter), run every dependent test off-peak and hidden from developers. Only these runs show which failures the selection missed, independent of what it selected.

## Sources
- notes/items/arxiv-org-abs-1810-05286.md: "learning test runs", Section IV-C; the latest week is held out

## History
- 2026-11-16 b32: created from Predictive Test Selection
