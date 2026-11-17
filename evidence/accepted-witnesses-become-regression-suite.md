---
name: Every later change replays all accepted witnesses
kind: technique
attached_to:
  - {to: score-final-state, as: technique}
---
Add each accepted witness, with its setup and expected output fixed, to a regression suite that every later change must replay, so a feature accepted earlier cannot silently break.

## Sources
- notes/items/arxiv-org-abs-2610-14161.md: Gungnir section 3.4; the agent may update site locations only

## History
- 2026-11-16 b52: created from Gungnir
