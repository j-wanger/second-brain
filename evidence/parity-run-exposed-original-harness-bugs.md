---
name: A port parity run exposed bugs in the original benchmark harness
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Checking a benchmark port against the original, the unpatched original harness scored 21.77% against the port; after fixing a wrong output path in its prompt and missing image dependencies it scored 33.72% against the port's 31.76%.

## Sources
- sources/repos/harbor-framework__harbor.md: ScienceAgentBench adapter README; 5 runs, 102 tasks, one agent and model; the original side is a patched harness, not upstream; 2 tasks non-deterministic

## History
- 2026-11-23 b179: created from Harbor note item 22 (measurement lens)
