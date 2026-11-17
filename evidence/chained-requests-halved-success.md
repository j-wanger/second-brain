---
name: Chained requests on the agent's own output halved success
kind: finding
attached_to:
  - {to: own-unchecked-output-compounds, as: evidence+}
---
Agents solved about 95% of single requests but only 51% mean pass@1 over chains of 20 requests, each built on the repo the last left, across ten models.

## Sources
- notes/items/arxiv-org-abs-2611-02207.md: BOBA, 280 chains from 140 repo histories, mini-swe-agent scaffold

## History
- 2026-11-16 b52: created from BOBA
