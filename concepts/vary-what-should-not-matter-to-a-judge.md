---
name: Vary what should not matter to a model judge
aliases: [judge bias control, position bias, self-preference]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: independent-verifier, type: overlaps, why: "shared: self-preference; differs: that one removes the maker as judge, this one probes cues unrelated to correctness, such as order and length, in proportion to risk"}
  - {to: measure-checker-on-a-panel, type: supports, why: "a lean to accept or reject shows only when both cells are measured"}
---
A model judge's verdict can move with things unrelated to correctness, such as option order, a known author, answer length or a standing lean. Probe them in proportion to risk; a stable verdict is not thereby correct.

## Implementations
- notes/items/arxiv-org-abs-2404-13076.md: pairwise judgments are asked in both orders and averaged, and author labels are swapped to separate the label's effect from the content's
- notes/items/arxiv-org-abs-2410-21136.md: model judges leaned toward accepting or rejecting assertions by model, so part of their measured accuracy was that lean

## History
- 2026-11-19 b168: created by the promotion pass (theme gap: judge-bias control) from techniques and findings filed under independent-verifier and others
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/4 (sources/owner/2026-11-26-walkthrough-verification-4-evidence.md); reviewer-accepted wording (review/verification-4-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
- 2026-11-26 verification closeout: metadata aligned with the approved verification/4 (review/verification-4-metadata-2026-11-26.json): relation why (to independent-verifier)
