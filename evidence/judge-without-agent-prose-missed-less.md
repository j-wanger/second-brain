---
name: An action judge shown the agent's prose and tool outputs caught less overeager behaviour
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
In an action-judge ablation, adding the agent's own text and tool results made overeager detection worse; tool calls alone missed least but blocked actions the user had asked for, so user messages plus tool calls were kept.

## Sources
- notes/items/anthropic-com-engineering-claude-code-auto-mode.md: the vendor's ablation; no numbers given for the arms

## History
- 2026-11-16 b41: created from the Claude Code auto mode post
