---
name: Admit a candidate rule after two sightings in a window
kind: technique
attached_to:
  - {to: gate-writes-by-expected-lifespan, as: technique}
---
Admit a candidate rule to the always-loaded file only after k sightings within a window of W sessions; under the stated cost conditions, k = 2 minimizes expected loss.

## Sources
- notes/items/arxiv-org-abs-2610-11007.md: Theorem 1; needs independent sightings with known rates

## History
- 2026-11-16 b30: created from the always-loaded context curation paper
