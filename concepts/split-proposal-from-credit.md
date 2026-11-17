---
name: End-scored prompt search is two problems, proposal and credit
status: dropped
aliases: [proposal and credit assignment, multi-stage prompt optimization]
kind: principle
parent: null
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: localize-the-edit-site, type: overlaps, why: "shared: finding which part moved the outcome; differs: that one contrasts failing and passing runs inside one prompt, this one assigns an end score across stages"}
---
Tuning the prompts of a multi-stage program scored only on its final output is two problems: proposing a few good candidates per stage, and working out which stage's choice moved the score. Treat them separately.

## Implementations
- notes/items/arxiv-org-abs-2406-11695.md: MIPRO proposes instruction and demo candidates per stage with a grounded proposer, then a TPE sampler over one categorical choice per stage assigns credit from minibatch scores

## History
- 2026-11-16 b55: created from the MIPRO paper note; no idea split prompt search into proposal and credit assignment
- 2026-11-16 f-b55: dropped (verifier b55, log 8375): the credit half is search-memory-as-tested-factors and the proposal half the proposer ideas; MIPRO moved there as an Implementations line
