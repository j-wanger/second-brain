---
name: Short clean-run checks pass unfixed rare flakes
kind: finding
attached_to:
  - {to: zero-count-bounds-the-rate, as: evidence+}
---
Among 119 known flaky tests that failed at least once in 500 runs, the median failure rate was 1.4%; an unfixed such test would still pass a 3-run clean check about 57% of the time, a 100-run check about 32%.

## Sources
- notes/items/microsoft-com-en-us-research-publication-a-study-on-the-lifecycle-of-flaky-tests.md: the note author's calculation from the study's reproducibility CSV, assuming independent runs

## History
- 2026-11-16 b48: created from the Microsoft flaky-test lifecycle study
- 2026-11-16 f-b48: statement: the 1.4% median is over the 119 flaky tests that failed at least once in 500 runs (verifier b48, log 7118)
