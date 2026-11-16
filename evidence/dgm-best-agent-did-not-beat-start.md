---
name: A replication found the archive search's best agent no better than its start
kind: finding
attached_to:
  - {to: search-from-an-archive, as: evidence-}
---
On SWE-bench Verified, a replication found the Darwin Godel Machine's released best agent did not beat its initial agent, and the original harness leaked failing hidden tests through a leftover pytest cache.

## Sources
- notes/items/gh-tejasvi-self-improving-agents-textbook-baselines.md: textbook-baselines replication of DGM
- conflicts with: archive-beats-greedy-search (DGM's own 50.0% vs 39.7% greedy, no significance tests)

## History
- 2026-11-16 f6: created from the b6 bound line on search-from-an-archive (verifier b6: a measured counter-result is evidence, not a bound line)
