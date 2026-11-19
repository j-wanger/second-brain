---
name: Trim kept context by what the next step actually used
kind: technique
attached_to:
  - {to: shortened-context-keeps-next-action, as: technique}
---
After fixing failures, take runs that succeeded with compression, show an analyzer one compressor input and output plus only the next step, list what was used and what could go, and rewrite the instruction for shorter output.

## Sources
- notes/items/arxiv-org-abs-2510-00615.md: ACON compression step, run once after one utility step

## History
- 2026-11-16 b29: created from ACON
- 2026-11-19 b169: moved from keep-loaded-context-small to shortened-context-keeps-next-action (consolidation): trims compressor output by what the next step used
