---
name: A rolling z-test drift detector false-alarmed on most drift-free streams
kind: finding
attached_to:
  - {to: many-comparisons-inflate-the-best, as: evidence+}
---
On drift-free monitoring streams, a rolling z-test, the common default, false-alarmed on 75%; a calibrated Page-Hinkley detector held alpha but missed a subtle real judge change.

## Sources
- notes/items/arxiv-org-abs-2606-15474.md: Section 5, replayed cached scores; the paper's anytime-valid betting process held its bound

## History
- 2026-11-17 b76: created from the judge-drift attribution paper
