---
name: Have the evaluation agent write its own critique of the tools
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Make the evaluation agent emit separate summary, feedback and response sections, so its critique of the tools, with per-task tool-call counts, feeds the next refinement.

## Sources
- notes/items/anthropic-com-engineering-writing-tools-for-agents.md: cookbook system prompt and report; useful only if a later step reads it

## History
- 2026-11-16 b49: created from Anthropic's writing-tools post
