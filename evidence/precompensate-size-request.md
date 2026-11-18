---
name: Pre-compensate a requested output size by a learned bias
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
A model asked for n items misses by an error scaling with n. Model realized size as requested size times a learned per-task bias, update it after each call (step 0.2), and request a corrected size within 2.5 times target.

## Sources
- sources/repos/ccsnow127__TeSearch.md: kernel.py and configs/default.yaml; serves the size niches of the archive (unmeasured)

## History
- 2026-11-17 b118: created from the TeSearch repo
