---
name: An independence model overpredicted flaky pipeline failures
kind: finding
attached_to:
  - {to: vary-noise-sources-across-repeats, as: evidence+}
---
A model treating test flakes as independent predicted 66.6% flaky pipeline failures with no rerun; the observed figure was 51.9%, because flakes cluster.

## Sources
- notes/items/mediatum-ub-tum-de-doc-1730194-1730194-pdf.md: Eq. 8 against six months of pipelines

## History
- 2026-11-16 b39: created from the flaky-test cost case study
