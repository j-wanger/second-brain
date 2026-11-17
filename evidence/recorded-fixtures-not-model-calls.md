---
name: Test model plumbing on recorded fixtures, not live calls
aliases: [no test spawns a model]
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Tests never call a model: record a few real outputs as fixtures and derive stall, truncation and rate-limit cases by patching them.

## Sources
- notes/items/gh-umputun-revmux.md: revmux has four recorded fixtures
- notes/items/gh-balanov-uncut.md: bench/proof.py runs a loopback scripted fake provider, records the exact JSON of each request and asserts on it (large file round trip, untruncated output, resume, exit paths); transport tests, not model tests
- notes/items/nullprogram-com-blog-2026-10-31.md: Prospero's fake provider picks a scripted fault (drop, stall, loop) by model name and checks the real binary's events, files, exit code and wall time
- sources/repos/Balanov__uncut.md: BENCHMARKS.md loopback proof with a scripted fake provider; transport only

## History
- 2026-11-16 b8: created from revmux
- 2026-11-16 b20: Sources line from UNCUT
- 2026-11-16 b24: gained a Sources line from Prospero
- 2026-11-17 b89: Sources line from the repo note
- 2026-11-17 f-b89: verifier b89 (log 13282): measured byte counts and exit code removed from the uncut Sources line, as the gh-balanov-uncut line already does; they are results, not part of the technique
