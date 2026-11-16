---
name: "A citation canonicalizer made zero invalid references partly built in"
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A reported drop to zero invalid judge references was partly built in: a canonicalizer rewrote common model aliases to valid paths and silently dropped unresolved references whenever at least one resolved.

## Sources
- notes/items/arxiv-org-abs-2607-03100.md: read in code; the note keeps the resolver and would count an unresolved citation against the claim

## History
- 2026-11-16 b42: created from Flow-A11y
