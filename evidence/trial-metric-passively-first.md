---
name: "Run a cheap metric passively before optimising it"
kind: technique
attached_to:
  - {to: search-on-denser-proxy, as: technique}
---
Before making a cheap metric a search target, compute it passively on existing runs; promote it only if it varies between candidates and correlates with the main score.

## Sources
- notes/items/gh-stamp-project-pitest-descartes.md: Descartes note's plan for pseudo-tested counts against planted-bug kills (proposed)
- notes/items/arxiv-org-abs-2410-10628.md: smell counts were never tied to fault detection and human tests show 98.8% Assertion Roulette, so keep them a logged diagnostic and promote only if they predict missed bugs
- notes/items/gh-kucherenko-jscpd.md: the jscpd note's plan: report a deterministic clone count first, and promote it to selection pressure or a gate only if it varies across agents and correlates with outcomes (proposed)
- notes/items/testsmells-org.md: before using smell counts as fitness, check on existing runs whether smell flags correlate with mutants caught or false failures
- notes/items/gh-arieslab-jnose.md: JNose note: check smell counts against kill rate on archived suites before selecting on them, since fewer, weaker tests lower smells

## History
- 2026-11-16 b28: created, from Descartes
- 2026-11-16 b58: Sources line from the testsmells.org catalogue; statement unchanged
- 2026-11-16 b55: Sources line added, from the test-smell census note
- 2026-11-16 b57: Sources line from jscpd
- 2026-11-17 b70: Sources line added, from JNose
