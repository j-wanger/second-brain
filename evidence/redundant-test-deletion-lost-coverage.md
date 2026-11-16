---
name: One in five "redundant" deleted tests carried unique coverage
kind: finding
attached_to:
  - {to: selective-repair, as: evidence+}
---
Of developer-deleted tests that still passed, 20% lowered coverage or mutation score (median 7% branch, 5% line, 12% mutation). The best similarity reducer found 54% of redundant tests overall and 0% in one project.

## Sources
- notes/items/2025-msrconf-org-details-msr-2025-technical-papers-24-understanding-test-deletio.md: 7% of deletions were redundant and 92% of those came from one project; the authors call the FAST-R reducer a candidate filter, not a deletion tool

## History
- 2026-11-16 b11: created from Understanding Test Deletion
