---
name: Cost loading options with cache reads discounted
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Count effective input as new input plus d times cache reads, and report cache writes separately; raw input tokens overstate the cost of a pre-loaded skill sitting in a cached prefix.

## Sources
- notes/items/arxiv-org-abs-2608-14943.md: methods section; d = 0.1 is a sensitivity setting, not a real price; multi-turn tasks use median effective input

## History
- 2026-11-16 b30: created from Skill Blocks
