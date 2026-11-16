---
name: Answers that code reads go through a typed tool call
aliases: [verdict as a tool call, structured output over parsed prose]
kind: pattern
parent: deterministic-baseline-first
hubs:
  - {hub: wasted-model-calls, role: primary}
relations: []
---
When code consumes an agent's answer (a verdict, a question with options), take it through a tool call with typed fields instead of parsing a text format. Text formats drift: extra sentences, dropped options, abandoned structure.

## Implementations
- notes/items/claude-com-blog-seeing-like-an-agent.md: a markdown question format failed often; a dedicated question tool with structured fields worked (unmeasured)

## History
- 2026-11-16 f5: created from evidence/answer-through-typed-tool (b5), which verifier b5 judged a general claim stored as a technique under an unrelated idea; placed under deterministic-baseline-first (code reads typed fields, no parsing judgment) with a weak hub fit
