---
name: "A tool-call check can allow, reject with a message, or halt"
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A check on each tool call returns one of three outcomes: allow; reject, where the call is blocked but the model gets a message and the run continues; or halt the run. The soft reject turns a check into feedback.

## Sources
- notes/items/gh-openai-openai-agents-python.md: tool guardrails in one agent SDK; read, not run
- notes/items/gh-anthropics-claude-agent-sdk-python.md: can_use_tool returns Allow, optionally with rewritten input or new rules, or Deny with a message and an optional interrupt
- sources/repos/openai__openai-agents-python.md: src/agents/tool_guardrails.py and docs/running_agents.md: allow, reject_content or raise_exception; checks run before an approval pause run again after it (unmeasured)

## History
- 2026-11-16 b14: created from the OpenAI Agents SDK
- 2026-11-16 b33: Sources line added from Reason Less, Verify More
- 2026-11-16 f-b33: Reason Less, Verify More Sources line removed (verifier b33, log 4375): its gates return only allow or reject, so it shares the topic, not the three-outcome statement
- 2026-11-16 b67: Sources line from the Claude Agent SDK for Python
- 2026-11-18 b146: Sources line from the OpenAI Agents SDK repo study
