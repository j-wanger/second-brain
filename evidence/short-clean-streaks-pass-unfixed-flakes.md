---
name: Short clean-run checks pass unfixed rare flakes
kind: finding
attached_to:
  - {to: zero-count-bounds-the-rate, as: evidence+}
---
From the study's data, flaky tests' median failure rate was 1.4%; were such a test not fixed at all, a 3-run clean check would still pass about 57% of the time and a 100-run check about 32%.

## Sources
- notes/items/microsoft-com-en-us-research-publication-a-study-on-the-lifecycle-of-flaky-tests.md: the note author's calculation from the study's reproducibility CSV, assuming independent runs

## History
- 2026-11-16 b48: created from the Microsoft flaky-test lifecycle study
