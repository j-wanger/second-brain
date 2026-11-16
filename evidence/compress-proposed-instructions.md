---
name: Cap the length of proposed instructions with a separate step
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
After a reflective step proposes a new instruction, a separate compression step enforces a length cap, so instructions do not grow by accretion across rounds.

## Sources
- notes/items/gh-stanfordnlp-dspy.md: GEPA's CompressInstruction in DSPy; the accretion risk is the note's inference from a prompt asking to include all niche facts

## History
- 2026-11-16 b23: created from DSPy
