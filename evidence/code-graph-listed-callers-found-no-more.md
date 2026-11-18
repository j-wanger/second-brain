---
name: A code graph put callers in the brief but found no more bugs
kind: finding
attached_to:
  - {to: agent-search-over-memory-backend, as: evidence+}
---
Giving a reviewer a code graph listed every broken caller in its brief (15/15 against 0/15) but did not raise bugs found (96/111 against 99/111): on small repositories it found callers by its own search.

## Sources
- sources/repos/openqodex__openqodex.md: docs/benchmark.md; one run, 14 cases, 3 repeats; the authors say the graph's worth on a big codebase is not shown

## History
- 2026-11-18 b147: created from the OpenQodex repo study
