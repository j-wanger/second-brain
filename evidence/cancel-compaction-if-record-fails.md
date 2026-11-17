---
name: Cancel compaction when the deterministic record cannot be built
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
If building the deterministic recovery record throws, cancel the compaction rather than let the harness fall back to a model-written summary.

## Sources
- notes/items/gh-fitchmultz-pi-posthorse.md: Posthorse src/rollover.ts, session_before_compact hook

## History
- 2026-11-17 b75: created from Posthorse
