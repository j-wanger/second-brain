---
name: A seed flag was accepted and silently ignored
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
  - {to: check-the-scoring-instrument, as: evidence+}
---
A run flag meant to vary question order across five seeds was accepted and silently dropped on 4 of 6 domains, seen by identical prompt hashes; an earlier 100% score came from a runner with no gold oracle.

## Sources
- sources/repos/razzant__ouroboros.md: devtools/benchmarks/README.md; single campaign

## History
- 2026-11-18 b151: created from the Ouroboros repo study
