---
name: A code graph put callers in the brief but found no more bugs
kind: finding
attached_to:
  - {to: agent-search-over-memory-backend, as: evidence+}
---
Giving a reviewer a code graph listed every broken caller in its brief (15/15 with it, 0/15 without) but bugs found barely changed (99/111 with it, 96/111 without; recall inconclusive): on small repositories it found callers by its own search.

## Sources
- sources/repos/openqodex__openqodex.md: docs/benchmark.md; one run, 14 cases, 3 repeats; the authors say the graph's worth on a big codebase is not shown

## History
- 2026-11-18 b147: created from the OpenQodex repo study
- 2026-11-18 f-b147: verifier b147 (log 19780): both pairs now read with-graph first; the second pair had been reversed and read as the graph lowering finds; the authors' inconclusive recall added
