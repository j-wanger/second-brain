---
name: Screen long tool output chunk by chunk before it enters context
kind: technique
attached_to:
  - {to: model-history-changed-only-where-content-enters, as: technique}
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
Classify long tool output chunk by chunk before it enters context: errors, short output and source reads always pass, first and last chunks stay, confident noise is archived behind a pointer, and a late verdict admits everything.

## Sources
- sources/repos/qybaihe__mu.md: packages/kyrn-judge/src/extension/features/admission.ts; output from 4000 characters, verdict wait 2 s; in the owner's sessions 35 of 42 verdicts came within 2 s

## History
- 2026-11-18 b151: created from the mu repo study
- 2026-11-19 b169: also attached to reduce-bulky-input-before-the-model-reads-it (consolidation), kept on model-history-changed-only-where-content-enters: member of the new idea reduce-bulky-input-before-the-model-reads-it
