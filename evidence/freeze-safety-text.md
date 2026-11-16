---
name: Freeze safety text so the optimizer cannot edit it
kind: technique
attached_to:
  - {to: gates-erode-redundant-safeguards, as: technique}
---
Make safety text read-only to the optimizer. It kept protection at a small clean-success cost (0.05 in one setting); neighbouring text can still reverse a rule's effect.

## Sources
- notes/items/arxiv-org-abs-2610-38392.md: Sec. 4.7; see neighbour-text-reversed-a-rule for the bypass

## History
- 2026-11-16 b19: created from the safeguard-erosion study
