---
name: Regex flags violations, a judge labels their cause
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Flag rule violations with a code scan, then send only flagged steps to a model judge that labels each a false positive, capability failure, deliberate drift or ambiguous. Steps with no edits and no text skip the judge.

## Sources
- sources/repos/Constraint-Drift__constraint-drift.md: classify_violations.py; null steps are auto-labelled capability failure, since judging file state alone risks a spurious complied verdict

## History
- 2026-11-17 b91: created from the constraint-drift repository
