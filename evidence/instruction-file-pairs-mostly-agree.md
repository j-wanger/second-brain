---
name: Same-topic sections across instruction files mostly agreed
kind: finding
attached_to:
  - {to: state-precedence-between-instruction-files, as: mixed}
---
Of 386 same-category section pairs across a repository's instruction files, 51.3% were complementary, 32.6% equivalent, 16.1% divergent and none contradictory; an offline labeller gave 41.5% divergent and 5.4% contradictory.

## Sources
- notes/items/arxiv-org-abs-2611-02383.md: RQ2, Table 1; the repo suggests the headline labels came from an LLM judge (kappa 0.45 with the offline labeller), so unverified
- sources/repos/mehedisresearch__AGIT-Template.md: rq2_consistency in the replication repo gives the same n=386 split; auto labels agreed with manual ones 60.4% (kappa 0.452)

## History
- 2026-11-17 b81: created from the agent instruction-file template study
- 2026-11-18 b140: Sources line added from the replication repo
- 2026-11-18 x: attached both for and against state-precedence-between-instruction-files; now one mixed attachment (owner ruling: mixed type)
