---
name: Chained requests on the agent's own output halved success
kind: finding
attached_to:
  - {to: own-unchecked-output-compounds, as: evidence+}
---
Agents solved about 95% of single requests but only 51% mean pass@1 over chains of 20 requests, each built on the repo the last left, across ten models.

## Sources
- notes/items/arxiv-org-abs-2611-02207.md: BOBA, 280 chains from 140 repo histories, mini-swe-agent scaffold
- sources/repos/amazon-agi__BOBA-bench.md: released leaderboard records, mean pass@1 51.2% over ten models; in 23-43% of attempts a later request broke an earlier passing test; supports the chain figure only: it reports 66-84% completion of individual requests, not about 95%, a disagreement with the paper note until the isolated-request records settle it

## History
- 2026-11-16 b52: created from BOBA
- 2026-11-17 b113: Sources line from the BOBA-bench repository; statement unchanged
- 2026-11-17 f-b113: BOBA-bench Sources line limited to the 51% chain figure (verifier b113, log 15909): the repository gives 66-84% per-request completion, which disagrees with the statement's about 95%; flagged, statement unchanged
