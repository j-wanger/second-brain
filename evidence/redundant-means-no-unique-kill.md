---
name: A test is redundant only if removing it loses nothing measured
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
Call a test redundant only when removing it loses no coverage and no killed mutant, that is, it has no unique kill; measure that with and without the test before deleting it.

## Sources
- notes/items/2025-msrconf-org-details-msr-2025-technical-papers-24-understanding-test-deletio.md: Section III-D definition with JaCoCo coverage and PIT mutation score

## History
- 2026-11-16 b11: created from Understanding Test Deletion
- 2026-11-16 b11: Sources line from the coverage-effectiveness study
- 2026-11-16 f-b11: coverage-effectiveness study Sources line removed (verifier b11: the paper does not define test redundancy, and the coverage-selects/kills-judge point is already on measure-checker-on-a-panel)
