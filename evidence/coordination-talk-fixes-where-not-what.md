---
name: Agent messages fixed where agents worked, not what they built
kind: finding
attached_to:
  - {to: single-writer-agents, as: evidence+}
---
Removing the message tool made no significant difference to success, though it cut merge conflicts; messages took up to 20% of steps. A first-turn plan lowered conflicts (29.4% vs 51.5%) but agents still disagreed on values.

## Sources
- notes/items/arxiv-org-abs-2601-13295.md: CooperBench; the first-turn plan result is correlational, not an ablation

## History
- 2026-11-16 b13: created from CooperBench
