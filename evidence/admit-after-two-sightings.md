---
name: Admit a candidate rule after two sightings in a window
kind: technique
attached_to:
  - {to: gate-writes-by-expected-lifespan, as: technique}
---
Admit a candidate rule to the always-loaded file only after k sightings within a window of W sessions; under the stated cost conditions, k = 2 minimizes expected loss.

## Sources
- notes/items/arxiv-org-abs-2610-11007.md: Theorem 1; needs independent sightings with known rates
- notes/items/gh-kunchenguid-backpass.md: any add, rewrite or removal needs quotes from 2 or more distinct sessions, counted by code; gap sightings count once per session and expire after 90 days
- sources/repos/kunchenguid__backpass.md: src/fold.js and VISION.md; a gap needs 2 distinct sessions, counted in a ledger across runs, and the model, not word overlap, judges whether sightings are one gap (unmeasured)

## History
- 2026-11-16 b30: created from the always-loaded context curation paper
- 2026-11-16 b31: Sources line from backpass; statement unchanged
- 2026-11-18 b136: Sources line added from the backpass repo study
