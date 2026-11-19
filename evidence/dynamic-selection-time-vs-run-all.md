---
name: Dynamic file-level test selection cut end-to-end time except on short suites
kind: finding
attached_to:
  - {to: validate-test-selection-against-full-suite, as: evidence+}
---
Over 615 revisions of 32 Java projects, file-level dynamic test selection cut end-to-end time to 68% of running everything on average, 46% for suites over a minute; every slowdown, up to 138%, was a suite under one minute.

## Sources
- notes/items/doi-org-10-1145-2771783-2771784.md: Ekstazi, ISSTA 2015, section 4; on Apache CXF, 54 h against 148 h over 189 revisions

## History
- 2026-11-16 b35: created from the Ekstazi paper
- 2026-11-19 b170: moved from cost-beside-accuracy to validate-test-selection-against-full-suite (consolidation): member of the new idea validate-test-selection-against-full-suite: saving against run-all; on short suites the overhead exceeded it
