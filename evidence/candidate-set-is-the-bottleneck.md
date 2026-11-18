---
name: Three own rollouts recover most loss; candidates limit the rest
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
Three deployed-agent rollouts per candidate recovered most of the selection loss. A model proposing fixes from the log gained 0.32, against 0.64 for matched selection over a better candidate set, so the candidate set, not verification, was the bottleneck.

## Sources
- notes/items/arxiv-org-abs-2610-38610.md: Section 7; 7-8B open models, text games
- sources/repos/lyj20071013__repairs-for-whom.md: repo manuscript; unverified first proposal 0.22, verified pipeline 0.32, better of its two proposals in hindsight 0.37

## History
- 2026-11-16 b11: created from Repairs for Whom
