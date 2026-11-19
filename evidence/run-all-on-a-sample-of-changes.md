---
name: Measure a test selection's misses by running everything on a sample
kind: technique
attached_to:
  - {to: label-independent-of-compared-systems, as: technique}
  - {to: validate-test-selection-against-full-suite, as: technique}
---
On a sample of changes (about a quarter), run every dependent test off-peak and hidden from developers. Only these runs show which failures the selection missed, independent of what it selected.

## Sources
- notes/items/arxiv-org-abs-1810-05286.md: "learning test runs", Section IV-C; the latest week is held out

## History
- 2026-11-16 b32: created from Predictive Test Selection
- 2026-11-19 f-b170: verifier b170 (log 22923): also attached to validate-test-selection-against-full-suite (technique): it is how a selector's misses are measured against running everything; kept on label-independent-of-compared-systems
