---
name: Redact with a wider net than you block
kind: technique
attached_to:
  - {to: approximate-toward-the-cheap-error, as: technique}
---
Redact before a model call with a wider net than the blocking patterns, since a redaction false positive costs a few characters while a blocking one denies wanted work; replace values with visible labelled markers, never silent deletion.

## Sources
- sources/repos/FailproofAI__failproofai.md: redact.ts; markers keep the count auditable and let the model see a secret was there; unmeasured

## History
- 2026-11-17 b93: created from the failproofai repo study
