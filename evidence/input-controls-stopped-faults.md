---
name: Stopping on failure, exact hashes and reverse matching stopped all constructed faults
kind: finding
attached_to:
  - {to: bind-check-to-hash, as: evidence+}
  - {to: guard-fails-closed, as: evidence+}
---
Across 19 constructed fault cases, stopping on any failed step or missing checker success stopped 11, exact-byte hashes with a read-time check stopped 4 more, and reverse matching stopped the last 3.

## Sources
- notes/items/arxiv-org-abs-2611-02676.md: Table II; controls built and tested on the same cohort with knowledge of the code

## History
- 2026-11-16 b19: created from the judge input-assurance paper
