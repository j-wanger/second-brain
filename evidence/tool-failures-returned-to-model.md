---
name: Return tool failures to the model as results
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Return tool failures to the model so the run can recover: a timeout returns an error message by default, and an unknown tool name can return an error output and run the model again instead of raising.

## Sources
- sources/repos/openai__openai-agents-python.md: src/agents/tool.py and docs/running_agents.md (unmeasured)

## History
- 2026-11-18 b146: created from the OpenAI Agents SDK repo study
