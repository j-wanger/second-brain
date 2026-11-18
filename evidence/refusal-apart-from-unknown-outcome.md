---
name: Return refusals as tool errors, apart from unknown outcomes
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Return every tool refusal as a flagged tool error with a code and, where one exists, the call to try instead; report a write that got no answer as outcome unknown, never as a refusal.

## Sources
- sources/repos/basicmachines-co__basic-memory.md: mcp/refusals.py: a 4xx answer means nothing was written, anything else is OUTCOME_UNKNOWN (unmeasured)
- sources/repos/langchain-ai__open-swe.md: mda/rt/tool_errors.py; a sandbox rejection before the command started returns recovery sandbox_transient and says nothing ran and nothing changed; unmeasured

## History
- 2026-11-17 b116: created from the Basic Memory repo note
- 2026-11-18 b137: Sources line from the open-swe repo study
