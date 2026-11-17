---
name: Let the agent pick concise or detailed tool output
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Give a tool a response format parameter (concise or detailed) so the agent asks for detail only when it needs it; in one example detailed output was 206 tokens against 72 concise.

## Sources
- notes/items/anthropic-com-engineering-writing-tools-for-agents.md: single example

## History
- 2026-11-16 b49: created from Anthropic's writing-tools post
