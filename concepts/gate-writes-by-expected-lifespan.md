---
name: Decide at write time whether something is worth storing
aliases: [storage gating, personalized memory policy, long-horizon vs transient]
kind: pattern
parent: note-is-a-bet
hubs:
  - {hub: store-fills-with-the-wrong-things, role: primary}
relations:
  - {to: deterministic-baseline-first, type: supports, why: an LLM gate lost to no gate; a code rule is the cheaper first try}
  - {to: ablation-ladder, type: supports, why: the no-gate arm is the mandatory baseline}
---
The bet is placed before writing: skip material unlikely to be needed again for this user (a one-off chat) so a fixed budget keeps what their ongoing work needs. A gate that guesses poorly does worse than storing everything.

## Implementations
- notes/items/arxiv-org-abs-2605-25535.md: PerMemBench wraps a memory system so write() returns early for sessions an LLM labels transient; greedy, context-window and project-note gates compared against an oracle

## History
- 2026-11-15 b3: created from PerMemBench as a child of note-is-a-bet (the bet made at write time rather than settled by outcomes)
- 2026-11-16 s2: hub review v2 applied (signed off): hub store-fills-with-the-wrong-things; statement replaced by the agreed text
- 2026-11-16 b30: admit-after-two-sightings (technique) attached from the always-loaded context curation paper; statement unchanged
