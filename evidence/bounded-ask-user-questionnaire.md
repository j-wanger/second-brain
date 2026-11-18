---
name: The ask-the-user tool is a small questionnaire addressed by position
kind: technique
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: technique}
---
Make the ask-the-user tool a bounded questionnaire: at most 4 questions, each with 2 to 4 described options and no Other option, addressed by position so the model never invents ids; fields nullable, not optional.

## Sources
- sources/repos/langfuse__langfuse.md: packages/shared/src/in-app-agent/questionnaire.ts; nullable fields keep the schema valid for strict tool calling (unmeasured)

## History
- 2026-11-18 b138: created from the langfuse repo study
