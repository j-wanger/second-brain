---
name: A strict acceptance rule held errors but missed most real gains at 50 cases
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
  - {to: sequential-test-trades-samples, as: evidence+}
---
In simulation, a sequential acceptance rule accepted no do-nothing change in 1,000 sequences, but with about 50 cases and 20 clean ones accepted a real gain in only 4 of 40 tries; about half with 200 cases.

## Sources
- sources/repos/openqodex__openqodex.md: docs/benchmark.md; simulated world shaped like the saved runs, plus one saved-run check

## History
- 2026-11-18 b147: created from the OpenQodex repo study
- 2026-11-18 f-b147: verifier b147 (log 19778): also attached to sequential-test-trades-samples, the idea of the sign-flip acceptance rule this result measures; statement unchanged
