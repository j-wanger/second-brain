---
name: Each context decision declares its cache impact, checked by a prefix watch
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Have every decision that may change context declare its prompt-cache impact; when a model request no longer starts with the one before it, log every decision that acted in between, so a point declaring none that rewrote history shows.

## Sources
- sources/repos/qybaihe__mu.md: docs/adding-a-decision-point.md and packages/kyrn-judge/src/extension/features/prefix.ts (unmeasured)

## History
- 2026-11-18 b151: created from the mu repo study
