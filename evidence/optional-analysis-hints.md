---
name: Add outside analysis to the context as hints the agent may ignore
kind: technique
attached_to:
  - {to: give-the-located-target, as: technique}
---
Add the results of an outside analysis, such as spectrum-based fault localization or a reproducer's output, to the search context as optional hints the agent may use or ignore.

## Sources
- sources/repos/AutoCodeRoverSG__auto-code-rover.md: app/agents/agent_search.py sbfl_prompt

## History
- 2026-11-17 b88: created from the AutoCodeRover repo copy
