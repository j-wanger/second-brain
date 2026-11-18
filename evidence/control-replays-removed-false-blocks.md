---
name: Control replays removed false blocks on unchanged skills
kind: finding
attached_to:
  - {to: replay-diff-regression-noise-or-drift, as: evidence+}
---
Without controls, replaying unchanged skills falsely blocked all 8 noise edits, and held 8 of 8 when a diverging control counted as uncertain; counting it as a pass gave a 0.99 pass rate over 122 pairs.

## Sources
- sources/repos/lloydjf__ratchet.md: docs/adr/0023-control-replays.md and the 2026-10-16 report; 8 edits over 2 repeats, and a real regression on a noisy task is not measurable from one replay

## History
- 2026-11-18 b138: created from the Ratchet repo study
