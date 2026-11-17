---
name: Naming the lines to edit gave more than retrieved examples in mutant generation
kind: finding
attached_to:
  - {to: give-the-located-target, as: evidence+}
---
In an ablation of a mutant generator, chunking the method and naming the lines to mutate gave the largest gain; retrieved bug-fix examples helped alone but added less once chunking was on.

## Sources
- notes/items/arxiv-org-abs-2603-24560.md: Sec 5.5; Java only; fine-tuning let 7B-14B models reach GPT-4o level

## History
- 2026-11-16 b67: created from SMART
