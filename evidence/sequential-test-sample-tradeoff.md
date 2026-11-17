---
name: A sequential test ran longer with no effect and saved samples with a strong one
kind: finding
attached_to:
  - {to: sequential-test-trades-samples, as: evidence+}
---
Under no effect the 2 sqrt(N) sequential test ran longer than a fixed-N test; with a true effect twice the design lift it saved 25 to 53% of samples.

## Sources
- notes/items/evanmiller-org-sequential-ab-testing-html.md: the post's tables

## History
- 2026-11-16 b67: created from Evan Miller's sequential A/B testing post
- 2026-11-17 f-b67: moved from many-comparisons-inflate-the-best to sequential-test-trades-samples (verifier b67, log 10519): the sample trade-off neither supports nor limits the parent's claim; statement unchanged
