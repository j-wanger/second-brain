---
name: Patches passing coverage-selected tests failed the full suite
kind: finding
attached_to:
  - {to: refine-to-green-overfits, as: evidence+}
  - {to: guard-fails-closed, as: evidence+}
---
Coverage-based selection cut tests run by 66-99% but was never compared with the full suite; 2 of 100 final patches passed in-loop tests and failed the final run, and some tasks selected 0 tests.

## Sources
- notes/items/arxiv-org-abs-2607-19653.md: PerfAgent selective validation with pytest-testmon; soundness came from the benchmark's own final full run; up to 10 may have escaped (inferred)

## History
- 2026-11-16 b33: created from PerfAgent
