---
name: Split a truncated extraction unit in half rather than cap its entries
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
When an extraction model rejects a unit as too large or truncates its output, halve the unit recursively to a floor, at most 256 calls per unit; never cap entry count instead, which silently drops entries.

## Sources
- sources/repos/kenn-io__agentsview.md: internal/recall/extract/client.go and manager.go; the floor is max_window_chars/8 capped at 2000 (unmeasured)

## History
- 2026-11-17 b134: created from the agentsview repo study
