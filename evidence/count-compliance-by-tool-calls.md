---
name: Count rule compliance from tool calls, deduplicated across summaries
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
When counting rule compliance from transcripts, remove items that summaries re-captured and count tool calls, not text mentions, since the loaded rule text also matches a plain search.

## Sources
- notes/items/gh-anthropics-claude-code-issues-89733.md: the note's method for counting its own transcripts

## History
- 2026-11-16 b44: created from Claude Code issue 89733 and the seatbelt plugin; keeps the counting instrument from scoring the rule's own text
