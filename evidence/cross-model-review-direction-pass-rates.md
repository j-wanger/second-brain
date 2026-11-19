---
name: A second model's review helped a weaker writer and hurt a stronger one
kind: finding
attached_to:
  - {to: independent-verifier, as: mixed}
---
On 116 contest tasks, Codex solo passed 71.6%, 89.7% with Claude review and 84.5% with Codex self-review; Claude solo passed 91.4%, dropping to 82.8% under Codex review. The direct cross-order contrast was not significant (p_BH = .144).

## Sources
- notes/items/arxiv-org-abs-2607-21656.md: Table 2; one model pair; the reviewer had to emit a full replacement program; each arm sampled its own draft; 18 Codex solo failures were fenced code the reviewer re-emits bare, so much of that gain may be format repair (the note's inference)

## History
- 2026-11-17 b84: created from the cross-model code review paper
- 2026-11-17 f-b84: also attached as evidence- to independent-verifier, and the fence confound added to Sources (verifier b84, log 12810): cross-model review cut the stronger writer from 91.4% to 82.8% while self-review left it unchanged
- 2026-11-18 x: attached both for and against independent-verifier; now one mixed attachment (owner ruling: mixed type)
