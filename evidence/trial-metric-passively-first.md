---
name: "Run a cheap metric passively before optimising it"
kind: technique
attached_to:
  - {to: search-on-denser-proxy, as: technique}
---
Before making a cheap metric a search target, compute it passively on existing runs; promote it only if it varies between candidates and correlates with the main score.

## Sources
- notes/items/gh-stamp-project-pitest-descartes.md: Descartes note's plan for pseudo-tested counts against planted-bug kills (proposed)
- notes/items/gh-kucherenko-jscpd.md: the jscpd note's plan: report a deterministic clone count first, and promote it to selection pressure or a gate only if it varies across agents and correlates with outcomes (proposed)

## History
- 2026-11-16 b28: created, from Descartes
- 2026-11-16 b57: Sources line from jscpd
