---
name: A third of fault-revealing tests had flaked in other builds
aliases: [test-level flaky labels hide regressions]
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
  - {to: exceptions-retire-by-check, as: evidence+}
---
In 10,000 builds of one CI tester, 897 of 2,343 fault-revealing tests (38.3%) flaked in other builds, and 1,974 of 2,415 failing builds (81.7%) held a fault-revealing test that had flaked before.

## Sources
- notes/items/conf-researchr-org-details-ase-2024-ase-2024-industry-showcase-5-the-importance-.md: Section 6.3, Table 6; one Chromium Linux tester, mostly web tests; fault-revealing means failed every rerun, not a confirmed bug
- notes/items/arxiv-org-abs-2302-10594.md: arXiv version, Section 7, Table 6: 897 of 2,343 (38.3%); it counts 1,766 of 2,415 failing builds holding only fault-revealing tests that had flaked before
- notes/items/arxiv-org-abs-2401-15788.md: cites that ignoring all failures of known flaky tests would have missed 76% of Chromium's true regressions

## History
- 2026-11-16 b20: created from the Chromium execution-failure flakiness paper
- 2026-11-16 b65: Sources line from the arXiv version of the Chromium study
- 2026-11-17 b82: Sources line from the flaky failure classifier evaluation (cited figure)
