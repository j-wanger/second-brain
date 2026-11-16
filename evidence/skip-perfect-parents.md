---
name: Spend no mutation on a parent already perfect on the sample
aliases: [skip perfect minibatch]
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
Before mutating a parent, check its score on the sampled minibatch; if it already scores perfect there, try no mutation, since the sample gives nothing to learn from.

## Sources
- notes/items/gh-gepa-ai-gepa.md: GEPA's reflective mutation proposer skips perfect minibatches

## History
- 2026-11-16 b8: created from GEPA
