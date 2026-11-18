---
name: "Many safety rules are phrased as facts with no imperative marker"
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence-}
  - {to: type-memory-by-distortion-tolerance, as: evidence-}
---
Rules phrased as facts, with no imperative marker, made up about 50% of openFDA safety text and 61% of LegalBench safety clauses; a regex detector reaches about 0.89 F1 only on explicit constraints.

## Sources
- sources/repos/searchsim-org__knowledge-triage-skill.md: references/classifier.md; no method or sample stated in the repo

## History
- 2026-11-18 b154: created from the knowledge-triage skill repo study; a limit on rule-based rule detection and on classifying memory by type
