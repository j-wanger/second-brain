---
name: A passage-level injection question beat a pattern scan
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
A passage-level injection question to a small judge caught 70 of 79 planted attacks in 80 real web results against 11 for a pattern scan, withholding 0 of 1,520 clean chunks at threshold 0.5.

## Sources
- sources/repos/qybaihe__mu.md: packages/kyrn-judge/src/decisions/tool-injection.ts; measured in the project the question was ported from, cited and not rerun here; judge model not stated

## History
- 2026-11-18 b151: created from the mu repo study
