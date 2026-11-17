---
name: Fault-revealing tests often had no flake history; flaky ones usually did
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
Over the last 35 builds, 87.9% of flaky tests had a nonzero flake rate, against 45.3% of fault-revealing tests.

## Sources
- notes/items/conf-researchr-org-details-ase-2024-ase-2024-industry-showcase-5-the-importance-.md: Section 4.3, Figure 1; one Chromium tester
- notes/items/arxiv-org-abs-2302-10594.md: arXiv version, Section 1: 87.9% of flaky tests and 45.3% of fault-revealing tests had flaked before

## History
- 2026-11-16 b20: created from the Chromium execution-failure flakiness paper
- 2026-11-16 b65: Sources line from the arXiv version of the Chromium study
