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
- notes/items/doi-org-10-5281-zenodo-23720889.md: preprint §6.1; the initial agent plus three textbook moves beat the released best agent by 30 points at a quarter of the cost; the leftover pytest cache names the hidden failing tests
- sources/repos/tejasvi__self-improving-agents-textbook-baselines.md: repo study; Sonnet 4.5 on fresh Verified tasks, the model change cannot be told apart from replication failure; the pytest cache was left in all 106 pytest-based tasks

## History
- 2026-11-16 f6: created from the b6 bound line on search-from-an-archive (verifier b6: a measured counter-result is evidence, not a bound line)
- 2026-11-16 b7: Sources line from the textbook-baselines preprint; statement unchanged
- 2026-11-18 b158: Sources line from the textbook-baselines repo study; statement unchanged
