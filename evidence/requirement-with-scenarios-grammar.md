---
name: Write requirements with trigger-and-outcome scenarios, linted
kind: technique
attached_to:
  - {to: agree-done-before-work, as: technique}
---
Write each requirement with SHALL or MUST and one or more WHEN/THEN scenarios; lint warns on long descriptions and on scenarios lacking a trigger or outcome, and a strict mode turns warnings into failures.

## Sources
- notes/items/gh-fission-ai-openspec.md: OpenSpec spec grammar, schema.yaml and validator.ts; descriptions over 500 characters warn
- notes/items/kiro-dev-docs-specs-concepts.md: Kiro writes acceptance criteria in the EARS shape WHEN [condition/event] THE SYSTEM SHALL [expected behavior]; nothing checks that a criterion follows the template

## History
- 2026-11-16 b57: created from OpenSpec
- 2026-11-16 b57: Sources line from Kiro specs docs
