---
name: A model reviewer's approved patches were wrong half the time
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
On 119 tasks with a reproducer, a model reviewer's patch decisions had accuracy 64.7%, precision 50.0% and recall 61.9%; without regression tests precision fell only to 48.3%.

## Sources
- notes/items/arxiv-org-abs-2408-02232.md: Table II, Fig. 6; precision compared against other tools' raw pass@1

## History
- 2026-11-16 b49: created from SpecRover
