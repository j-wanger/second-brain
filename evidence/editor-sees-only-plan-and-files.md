---
name: The formatting call sees only the plan and the files
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Give the second, formatting call a trimmed context: no conversation history and no repo map, only the files in play and the first call's text as its one message.

## Sources
- notes/items/aider-chat-2024-09-26-architect-html.md: not ablated separately from the split
- sources/repos/Aider-AI__aider.md: architect_coder.py: the editor gets empty history, map_tokens 0, no prompt caching and a narrower edit-only system prompt; read in code

## History
- 2026-11-16 b48: created from Aider's architect/editor post
- 2026-11-16 f-b48: moved to answers-code-reads-go-through-typed-tools (verifier b48, log 7214): separate-solving-from-formatting dropped as a rival node
- 2026-11-17 b87: refined with the aider repo note; statement unchanged
