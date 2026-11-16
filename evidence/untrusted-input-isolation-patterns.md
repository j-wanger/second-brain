---
name: Design so untrusted input cannot trigger consequential actions
aliases: [prompt injection design patterns, dual LLM, plan-then-execute, CaMeL]
kind: technique
attached_to:
  - {to: lethal-trifecta, as: technique}
---
Once untrusted input is read, it must not trigger consequential actions: fix tool calls before reading it, let a privileged model never see it, have sub-agents return only narrow results such as yes/no, or track taint in generated code.

## Sources
- notes/items/simonwillison-net-2025-jun-16-the-lethal-trifecta.md: design-patterns paper (arXiv:2506.08837): action-selector, plan-then-execute, LLM map-reduce, dual LLM, code-then-execute, context-minimization; it accepts general agents are unlikely to get reliable guarantees

## History
- 2026-11-16 b6: created from Willison's lethal trifecta post
