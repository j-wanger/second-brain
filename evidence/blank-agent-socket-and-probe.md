---
name: Blank the agent socket in child environments and probe for keys
kind: technique
attached_to:
  - {to: agent-inherits-ambient-capabilities, as: technique}
---
Never mount the host SSH agent socket into agent run containers; blank it in child environments, and probe from a real child process whether an agent holding keys answers.

## Sources
- notes/items/news-ycombinator-com-item-id-50422628.md: the note's proposal; whether an empty value means no agent is unverified

## History
- 2026-11-16 b48: created from the HN SSH-agent forwarding thread
