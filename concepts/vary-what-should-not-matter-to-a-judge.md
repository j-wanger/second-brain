---
name: Vary what should not matter to a model judge
aliases: [judge bias control, position bias, self-preference]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: independent-verifier, type: overlaps, why: "shared: self-preference; differs: that one removes the maker as judge, this one controls every cue unrelated to correctness, including order and length"}
  - {to: measure-checker-on-a-panel, type: supports, why: "a lean to accept or reject shows only when both cells are measured"}
---
A model judge's verdict can move with things unrelated to correctness, such as option order, a known author, answer length or a standing lean to accept or reject. Swap order, hide or shuffle authorship, and trust only verdicts that hold.

## Implementations
- notes/items/arxiv-org-abs-2404-13076.md: pairwise judgments are asked in both orders and averaged, and author labels are swapped to separate the label's effect from the content's
- notes/items/arxiv-org-abs-2410-21136.md: model judges leaned toward accepting or rejecting assertions by model, so part of their measured accuracy was that lean

## History
- 2026-11-19 b168: created by the promotion pass (theme gap: judge-bias control) from techniques and findings filed under independent-verifier and others
