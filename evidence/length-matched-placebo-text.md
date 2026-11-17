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
- notes/items/arxiv-org-abs-2604-11088.md: random, shuffled and wrong-domain rule files of the same kind as placebo arms; any rules beat none, so a variant must beat priming, not just absence

## History
- 2026-11-16 b8: created from dokimi
- 2026-11-16 b58: Sources line from the rule-file study; statement unchanged
