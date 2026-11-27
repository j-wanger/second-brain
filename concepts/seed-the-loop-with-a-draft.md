---
name: Start a loop from a checked draft when it helps
aliases: [seed draft, warm start from a zero-shot output]
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: build-on-the-surviving-parent, type: overlaps, why: "shared: the loop improves an existing artifact instead of starting over; differs: there a round may build on the best candidate so far, here the loop may start from a checked existing artifact or draft"}
---
Use an existing artifact or draft when it helps, preserving source and status; check it, and revise or discard it only within existing authority. No seed call is mandatory, and a draft alone establishes neither truth nor approval.

## Implementations
- notes/items/arxiv-org-abs-2503-14713.md: TestForge starts its OpenHands loop from a zero-shot GPT-4o test file when one exists

## History
- 2026-11-17 b79: created from TestForge; no idea covered seeding an agent loop with a one-shot draft
- 2026-11-17 f-b79: statement reworded (verifier b79, log 12100): the mechanism sentence ('starting from nothing spends the loop's turns rebuilding what one call gives') is not in the source, which reports only the ablation
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/3 (sources/owner/2026-11-26-walkthrough-harness-engineering-3-working-method.md); reviewer-accepted wording (review/harness-engineering-3-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): relation why (to build-on-the-surviving-parent)
- 2026-11-26 harness-engineering closeout: statement punctuation or length adjusted to meet lint (at most two sentences; body cap), same meaning as the reviewer-accepted draft; for the reviewer's check
- 2026-11-27 improving-the-harness closeout: relation why (to build-on-the-surviving-parent) revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-metadata-2026-11-27.json); Atlas recording at the improving-the-harness theme closeout.
