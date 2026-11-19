---
name: Without ground-truth labels, playbook gains vanished or reversed
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: mixed}
---
Without ground-truth labels, a self-improving playbook's finance gains mostly vanished (FiNER +0.4 offline, -3.4 online), because noisy feedback polluted the context.

## Sources
- notes/items/arxiv-org-abs-2510-04618.md: ACE section 4.4

## History
- 2026-11-16 b29: created from ACE
- 2026-11-17 f-b95: also attached to user-reactions-as-labels as evidence- (verifier b95, log 14005): a limit on learning from noisy feedback
- 2026-11-18 x: attached both for and against self-correction-needs-external-signal; now one mixed attachment (owner ruling: mixed type)
