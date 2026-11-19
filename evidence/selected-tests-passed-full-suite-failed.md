---
name: Patches passing coverage-selected tests failed the full suite
kind: finding
attached_to:
  - {to: refine-to-green-overfits, as: evidence+}
  - {to: guard-fails-closed, as: evidence+}
  - {to: validate-test-selection-against-full-suite, as: evidence+}
---
Coverage-based selection cut tests run by 66-99% but was never compared with the full suite; 2 of 100 final patches passed in-loop tests and failed the final run, and some tasks selected 0 tests.

## Sources
- notes/items/arxiv-org-abs-2607-19653.md: PerfAgent selective validation with pytest-testmon; soundness came from the benchmark's own final full run; up to 10 may have escaped (inferred)

## History
- 2026-11-16 b33: created from PerfAgent
- 2026-11-19 f-b170: verifier b170 (log 22923): also attached to validate-test-selection-against-full-suite (evidence+): a selector never compared with the full suite let failing patches through, caught only by the final full run
