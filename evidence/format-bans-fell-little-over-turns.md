---
name: Formatting bans stated once fell only a little over 20 turns
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence-}
  - {to: restraint-needs-a-missing-permission, as: evidence-}
---
Pooled over models with per-rule data, compliance with formatting bans stated once fell from 93% at turn 5 to 85% at turn 25; rules requiring a mark were lower at turn 5 (85% vs 93%).

## Sources
- notes/items/arxiv-org-abs-2604-20911.md: the note's recount of the paper's control-arm data; formatting rules, temperature 0, synthetic chat, one author, no per-rule data on Claude models

## History
- 2026-11-17 b84: created from the omission-versus-commission rule decay paper
- 2026-11-17 f-b84: evidence+ on enforce-advice-at-action-points changed to evidence-, and attached as evidence- to restraint-needs-a-missing-permission (verifier b84, log 12754): text bans mostly held over turns, which limits text-rule decay, and requirement rules held worse than bans (85% vs 93%), against add-a-step rules being followed more readily
