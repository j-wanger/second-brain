---
name: A 99.2%-precise flakiness classifier called most real faults flaky
kind: finding
attached_to:
  - {to: trivial-baseline-beside-skewed-scores, as: evidence+}
---
On 217,503 flaky against 2,320 real-fault failures, a test-source classifier had 99.2% precision but called 76.2% of real-fault failures flaky (MCC 0.20). An execution-level model cut that miss rate to 20.3%; MCC stayed 0.25.

## Sources
- notes/items/conf-researchr-org-details-ase-2024-ase-2024-industry-showcase-5-the-importance-.md: Sections 6.1-6.2, Tables 4-5; the released execution model sees only test text; one Chromium tester
- notes/items/arxiv-org-abs-2302-10594.md: arXiv version of the same Chromium study; RQ1 Table 4 (99.2% precision, MCC 0.20, 76.2% of faults called flaky), RQ2 Table 5 (MCC 0.25, 20.3% missed)

## History
- 2026-11-16 b20: created from the Chromium execution-failure flakiness paper
- 2026-11-16 b65: Sources line from the arXiv version of the Chromium study
