---
name: "Link child-agent traces by named id and account for every line"
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
When reading session transcripts, link each subagent file only by a named id, never by position or time, and account for every input line in the result.

## Sources
- notes/items/gh-yzhao062-agentpile.md: formats/claude_code.py, run.dataset accounting

## History
- 2026-11-17 b69: created from agentpile
