---
name: Split a session into turns at real user prompts, not log entries
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
To review an agent session, start a turn only at a real user prompt, start a continuation turn at a compaction summary instead of a new prompt, and label each turn with its tool-call count per tool.

## Sources
- sources/repos/simonw__claude-code-transcripts.md: src/claude_code_transcripts/__init__.py counts tool_use blocks per tool name and sets is_continuation from the isCompactSummary flag (unmeasured)

## History
- 2026-11-18 b155: created from the claude-code-transcripts repo study
