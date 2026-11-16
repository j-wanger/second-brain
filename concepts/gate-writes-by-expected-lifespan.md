---
name: Decide at write time whether something is worth storing
aliases: [storage gating, personalized memory policy, long-horizon vs transient]
kind: pattern
parent: note-is-a-bet
hubs:
  - {hub: agent-memory, edge: used_for, part: "what to write under a fixed memory budget", conditions: "the gate must beat no gate on the same cases; gates that carry a structure forward lock onto old projects after usage shifts", evidence: "PerMemBench: oracle gate beats no gate at budgets 100-200; LLM gates seeing one session or a summary window did worse than no gate; structure-aware gate F1 0.80-0.84, marginal gain, scored with hindsight", cost: "a classifier call per session"}
relations:
  - {to: deterministic-baseline-first, type: supports, why: "an LLM gate lost to no gate; a code rule is the cheaper first try"}
  - {to: ablation-ladder, type: supports, why: "the no-gate arm is the mandatory baseline"}
---
The bet is placed before writing: skip material unlikely to be needed again (a one-off chat) so a fixed budget keeps what ongoing work needs. A gate that guesses poorly does worse than storing everything.

## Implementations
- notes/items/arxiv-org-abs-2605-25535.md: PerMemBench wraps a memory system so write() returns early for sessions an LLM labels transient; greedy, context-window and project-note gates compared against an oracle

## History
- 2026-11-15 b3: created from PerMemBench as a child of note-is-a-bet (the bet made at write time rather than settled by outcomes)
