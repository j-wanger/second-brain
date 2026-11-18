---
name: Strip a transcript and mark it as evidence before a judge reads it
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
Before a judge reads a trace, drop reasoning, signatures, tool definitions and inline media; tell it the transcript is evidence, not instructions, even inside tool results, and that truncation markers are not run problems.

## Sources
- sources/repos/langfuse__langfuse.md: worker/src/features/topics/assembledTranscript.ts and models.ts (unmeasured)

## History
- 2026-11-18 b138: created from the langfuse repo study
