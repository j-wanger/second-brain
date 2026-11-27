---
name: "A parent perfect on the sample may be skipped for mutation"
aliases: [skip perfect minibatch]
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
Before mutating a parent, check its score on the sampled minibatch; one design skips mutation when it scores perfect there, as that sample gives no failure to learn from, though a perfect sample does not show all needs are met.

## Sources
- notes/items/gh-gepa-ai-gepa.md: GEPA's reflective mutation proposer skips perfect minibatches

## History
- 2026-11-16 b8: created from GEPA
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
