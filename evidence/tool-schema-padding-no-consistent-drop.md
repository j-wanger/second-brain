---
name: Padding with unused tool schemas did not consistently lower rule compliance
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence-}
---
Adding 20 unused tool schemas to the context did not consistently lower formatting-rule compliance against the control arm, weakening the claim that context length drove the rules' decay.

## Sources
- notes/items/arxiv-org-abs-2604-20911.md: arm B against control; control contexts held only 2.8k to 10.6k tokens, and the model's own replies repeating required marks stays an open confound

## History
- 2026-11-17 b84: created from the omission-versus-commission rule decay paper
