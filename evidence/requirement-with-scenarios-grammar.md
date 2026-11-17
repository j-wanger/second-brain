---
name: Write requirements with trigger-and-outcome scenarios, linted
kind: technique
attached_to:
  - {to: agree-done-before-work, as: technique}
---
Write each requirement with SHALL or MUST and one or more WHEN/THEN scenarios; lint warns on long descriptions and on scenarios lacking a trigger or outcome, and a strict mode turns warnings into failures.

## Sources
- notes/items/gh-fission-ai-openspec.md: OpenSpec spec grammar, schema.yaml and validator.ts; descriptions over 500 characters warn

## History
- 2026-11-16 b57: created from OpenSpec
- 2026-11-16 b57: Sources line from Kiro specs docs
- 2026-11-16 f-b57: Kiro Sources line removed (verifier b57, log 8773): Kiro has the sentence shape but no scenarios block and no lint, the same topic, not this statement
