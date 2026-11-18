---
name: Have each step emit tagged module sections so an error has one owner
kind: technique
attached_to:
  - {to: label-first-unrecoverable-step, as: technique}
---
Prompt the agent to write memory, reflection, plan and action in tagged sections every step. Judge each section only against the step's input and the sections upstream of it, so an error is attributed to one module.

## Sources
- sources/repos/ulab-uiuc__AgentDebug.md: agentdebug/environments/prompts/alfworld.py and detector/fine_grained_analysis.py; read, not run

## History
- 2026-11-18 b161: created from the AgentDebug repo note
