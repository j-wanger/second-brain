---
name: Reset a forced tool choice after the call
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
When the harness forces the model to call a tool, reset the tool choice to auto after the call, since the tool result goes back to the model and a still-forced choice makes it call the tool again, endlessly.

## Sources
- sources/repos/openai__openai-agents-python.md: src/agents/agent.py reset_tool_choice, on by default, and docs/agents.md (unmeasured)

## History
- 2026-11-18 b146: created from the OpenAI Agents SDK repo study
