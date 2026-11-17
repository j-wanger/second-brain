---
name: Checking a test after every observation raised false positives to 26%
kind: finding
attached_to:
  - {to: many-comparisons-inflate-the-best, as: evidence+}
---
Checking an A/B test after every observation up to 150 and stopping at the first 5% result gave a 26.1% false-positive rate.

## Sources
- notes/items/evanmiller-org-sequential-ab-testing-html.md: from Miller's companion post How Not To Run an A/B Test, as the note reports it

## History
- 2026-11-16 b67: created from Evan Miller's sequential A/B testing post
