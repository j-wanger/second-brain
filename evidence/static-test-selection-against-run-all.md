---
name: Test selection judged on time and misses against running everything
kind: finding
attached_to:
  - {to: validate-test-selection-against-full-suite, as: evidence+}
---
Across 985 revisions of 22 Java projects, class-level static selection ran 29.4% of tests in 62.5 to 68.2% of the run-all time and missed tests in 0.2% of revisions; method level took 695% and missed in 10.6%.

## Sources
- notes/items/doi-org-10-1145-2950290-2950361.md: FSE 2016, sections 4.2 to 4.3; "missed" means disagreement with a dynamic selector, not a test shown to fail; Java bytecode, single-module projects, no data files
- notes/items/doi-org-10-1145-2950290-2950361.md: dynamic selection lost to running everything in five projects, all with suites under 5 seconds

## History
- 2026-11-16 b11: created from the static regression test selection study
- 2026-11-19 b170: moved from cost-beside-accuracy to validate-test-selection-against-full-suite (consolidation): member of the new idea validate-test-selection-against-full-suite: misses and time of selection against running everything
