---
name: A frozen harness decided in about half a second
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
A frozen code harness with a cheap judge model made a full decision in 568 ms median (657 ms P95) against 678 ms (1,495 ms) for the initial harness; single judge requests took 269 ms median.

## Sources
- sources/repos/TianyuCodings__JevHarness.md: README timings from 12 games per harness, cache misses only; the authors say it is not a controlled comparison and no every-step model baseline was run

## History
- 2026-11-17 b106: created from the JevHarness repo study
- 2026-11-17 f-b106: moved from deterministic-baseline-first to record-harness-version (verifier b106, log 15182): with no every-decision model baseline, the timings compare two harness versions
