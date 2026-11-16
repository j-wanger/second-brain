---
name: An independent verifier caught more seeded faults than the builder's tests
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
An independent verifier caught 95.4% of 46 seeded faults against 85.1% for the builder's own tests; 11 faults favoured the verifier, 1 the builder, 34 tied (p = 0.006).

## Sources
- notes/items/arxiv-org-abs-2610-28667.md: Table IV; three Python services, one builder model; measured written tests, not code review

## History
- 2026-11-16 b27: created from the independent verifier study
