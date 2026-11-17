---
name: "Run a cheap metric passively before optimising it"
kind: technique
attached_to:
  - {to: search-on-denser-proxy, as: technique}
---
Before making a cheap metric a search target, compute it passively on existing runs; promote it only if it varies between candidates and correlates with the main score.

## Sources
- notes/items/gh-stamp-project-pitest-descartes.md: Descartes note's plan for pseudo-tested counts against planted-bug kills (proposed)
- notes/items/testsmells-org.md: before using smell counts as fitness, check on existing runs whether smell flags correlate with mutants caught or false failures

## History
- 2026-11-16 b28: created, from Descartes
- 2026-11-16 b58: Sources line from the testsmells.org catalogue; statement unchanged
