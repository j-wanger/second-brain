---
name: Seeding a redactor with known values beat patterns and NER on free text
kind: finding
attached_to:
  - {to: keep-private-values-out-of-context, as: evidence+}
---
On 1,000 free-text records, a redactor seeded with known real values leaked 1.8% of names and contact details, against 80.4% for pattern matching and 17.6% for patterns plus a PII NER model.

## Sources
- sources/repos/lemonadesaltbagel__veil.md: README.md and docs/RESEARCH.md, ai4privacy data; the authors' own runs, an earlier table gives 83% for patterns

## History
- 2026-11-18 b138: created from the veil repo study
