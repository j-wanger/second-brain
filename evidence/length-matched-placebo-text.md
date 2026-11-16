---
name: Placebo and shuffled text arms for a context layer
aliases: [equal-length placebo, shuffled control]
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Beside the arm with a context layer, run a placebo arm (domain-mismatched text of equal length) and a shuffled arm (the same text, seeded shuffle), so gains from length or wording are separated from gains from content.

## Sources
- notes/items/gh-intel-dokimi.md: dokimi's novelty controls

## History
- 2026-11-16 b8: created from dokimi
