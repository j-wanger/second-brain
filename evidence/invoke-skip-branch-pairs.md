---
name: Compare call and skip from a shared replayed prefix
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Replay the environment to a shared prefix, then roll out several continuations that call the skill and several that skip it; drop a skip branch that calls a skill anyway as contaminated.

## Sources
- notes/items/arxiv-org-abs-2606-00510.md: Sec. 4.2; 4 invoke and 4 skip continuations at the highest-entropy steps; used to build preference pairs

## History
- 2026-11-16 b30: created from Skill or Skip
