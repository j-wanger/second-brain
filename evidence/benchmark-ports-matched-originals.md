---
name: Benchmark ports run with the same pinned agent matched the original harness
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Across a dozen benchmark ports to one harness framework, the same pinned agent and model scored close on original and port, such as 0.563 vs 0.545, 35.7 vs 36.3 and 58.00% vs 57.89%; one port needed an adapter patch first.

## Sources
- sources/repos/harbor-framework__harbor.md: adapter READMEs; mostly 3 to 6 runs, some on cost-saving subsets, some chained through an older adapter; one comparison regraded the same outputs only (identical); per-run scores varied up to 10 points

## History
- 2026-11-23 b179: created from Harbor note items 23-34 (measurement lens)
