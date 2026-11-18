---
name: "Link child-agent traces by named id and account for every line"
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
When reading session transcripts, link each subagent file only by a named id, never by position or time, and account for every input line in the result.

## Sources
- notes/items/gh-yzhao062-agentpile.md: formats/claude_code.py, run.dataset accounting
- sources/repos/open-inspect__background-agents.md: docs/plans/task-activity-nesting.md: a live activity view nests a sub-agent's events under the parent's task call by an explicit owner id, not timing; an event with no matching task stays top-level (unmeasured)

## History
- 2026-11-17 b69: created from agentpile
- 2026-11-18 f-fix-b147: Sources line from the Open-Inspect repo study, in place of the dropped rival nest-subagent-events-by-owner-id (verifier fix-b147, log 20142)
