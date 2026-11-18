---
name: An outcome judge labels claimed but unconfirmed actions apart
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
An outcome judge bases each trace's state on results, not the assistant's words: an action the assistant says happened with no confirming tool result is labelled Unconfirmed, apart from completed, partial, needs-input and not-completed.

## Sources
- sources/repos/langfuse__langfuse.md: packages/shared/src/topics/default-facets.ts; a returned draft counts as a delivered draft, not a sent message (unmeasured)

## History
- 2026-11-18 b138: created from the langfuse repo study
