---
name: Repair a spec by contrasting the chosen program with rejected ones
kind: technique
attached_to:
  - {to: find-ambiguity-by-divergent-readings, as: technique}
---
Show the model the selected program and up to 5 rejected programs, each with an input where they diverge. It names the ambiguous span, then writes a minimal rewrite admitting only the selected behaviour.

## Sources
- notes/items/arxiv-org-abs-2505-07270.md: SpecFix requirement_repair and fault_localization, Sec. IV-B

## History
- 2026-11-16 b26: created from SpecFix
