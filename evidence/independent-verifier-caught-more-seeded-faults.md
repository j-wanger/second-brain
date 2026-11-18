---
name: An independent verifier caught more seeded faults than the builder's tests
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
An independent verifier caught 95.4% of 46 seeded faults against 85.1% for the builder's own tests; 11 faults favoured the verifier, 1 the builder, 34 tied (p = 0.006).

## Sources
- notes/items/arxiv-org-abs-2610-28667.md: Table IV; three Python services, one builder model; measured written tests, not code review
- sources/repos/besionisrael__assure-harness.md: README H1; 3 services, 5 runs, seeded faults; a runner defect excluded parametrized verifier tests, so the authors call it conservative

## History
- 2026-11-16 b27: created from the independent verifier study
- 2026-11-17 b116: Sources line from the assure-harness repo note; statement unchanged
