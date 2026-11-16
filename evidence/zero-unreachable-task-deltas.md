---
name: Zero score changes on tasks an edit cannot reach, at a false-accept risk
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Parse the candidate's diff for touched symbols and set to zero the deltas of validation tasks it cannot reach, which cuts the standard error. Under-inclusion pushes toward false accepts, so broad edits are declared unlocalizable.

## Sources
- notes/items/gh-skillberry-ai-cap-evolve.md: footprint.py; the authors' docstring states the false-accept risk; unmeasured

## History
- 2026-11-16 b23: created from cap-evolve
