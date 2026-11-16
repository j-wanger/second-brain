---
name: Failing tests were deleted more than repaired, mostly because their API was gone
kind: finding
attached_to:
  - {to: propagate-invalidation, as: evidence+}
---
Across releases of six Java libraries, failing tests were deleted (1,594) more often than repaired (1,121). Over 92% of the deleted ones no longer compiled because the tested API was gone, and all 30 sampled others were obsolete.

## Sources
- notes/items/doi-org-10-1145-2393596-2393634.md: FSE 2012, Section 4.4; library releases, where deletions follow API removal, not deliberate test cuts

## History
- 2026-11-16 b35: created from the test-suite evolution study
