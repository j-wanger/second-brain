---
merged_into: answers-code-reads-go-through-typed-tools
name: Take answers code must read through a typed tool call
aliases: [verdict as a tool call, structured output over parsed prose]
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
When code consumes an agent's answer (a verdict, a question with options), require a tool call with typed fields instead of parsing a text format. Text formats drift: extra sentences, dropped options, abandoned structure.

## Sources
- notes/items/claude-com-blog-seeing-like-an-agent.md: a markdown question format failed often; a dedicated AskUserQuestion tool with structured fields worked (no numbers)

## History
- 2026-11-16 b5: created from "Seeing like an agent"
- 2026-11-16 f5: promoted to the idea answers-code-reads-go-through-typed-tools (verifier b5: wrong kind)
