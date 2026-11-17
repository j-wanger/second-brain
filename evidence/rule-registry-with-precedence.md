---
name: Keep rules in a fixed-shape registry that says which rule wins
kind: technique
attached_to:
  - {to: state-precedence-between-instruction-files, as: technique}
---
Give each rule a fixed shape (symptom, detectors, written exceptions, fix, sources) and related links saying which rule wins when two describe the same symptom; keep numeric thresholds in a separate table.

## Sources
- notes/items/gh-zhen-bo-smell-check.md: references/rules-code.md, rules-test.md and presets.md (unmeasured)

## History
- 2026-11-16 b57: created from smell-check
