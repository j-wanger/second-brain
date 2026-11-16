---
name: Tests of deleted code often outlived it
kind: finding
attached_to:
  - {to: propagate-invalidation, as: evidence+}
---
In seven Java projects, 91.4% of deleted tests were obsolete because the code they called was gone; 38% of those were removed in a later commit than their code, median 1 day, up to 31 days.

## Sources
- notes/items/2025-msrconf-org-details-msr-2025-technical-papers-24-understanding-test-deletio.md: DelTest, 24,431 hand-confirmed deleted tests; deletion touched 0.47% of commits and 83.2% of deleted tests went with their whole test class; organic deletion, not a deliberate test diet

## History
- 2026-11-16 b11: created from Understanding Test Deletion
