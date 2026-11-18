---
name: A prompt optimizer kept paying to re-check a solved prompt
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
In one reflective prompt optimizer the proposer was 1–12% of tokens. On a task one reflection solves, it kept checking the solved prompt on about 48 minibatches, 64–82% of its tokens, after the search set scored 1.0.

## Sources
- sources/repos/shangliy__lineage-is-memory.md: benchmarks/evolution/README.md traced reruns of GEPA 0.0.7, 5 runs per cell, mostly gpt-4.1-mini; a simpler loop stops once the search set is solved

## History
- 2026-11-18 b155: created from the lineage-is-memory repo study
