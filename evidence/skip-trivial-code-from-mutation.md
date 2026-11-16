---
name: "Skip already trivial methods so the mutation report stays actionable"
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Leave out methods that are already trivial (empty, constant returns, getters and setters, pure delegation, hashCode, toString, short methods), whose survivors no one would act on, so the report stays actionable.

## Sources
- notes/items/gh-stamp-project-pitest-descartes.md: Descartes StopMethodMatchers.java and SkipShortMethodsFilter

## History
- 2026-11-16 b28: created, from Descartes
