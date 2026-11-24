---
name: Give each optimized text a stated role
aliases: [role description]
kind: pattern
parent: null
theme: improving-the-harness
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations: []
---
When a model optimizes or reads several pieces of text, give each one a short description of its role, so the optimizer or agent knows what that text is for.

## Implementations
- notes/items/gh-zou-group-textgrad.md: TextGrad gives every optimized text variable a role description, sent with it to the optimizer; its docstring claims the role has a huge impact on optimization (authors' claim, unmeasured)

## History
- 2026-11-17 f-b73: created (verifier b73, log 11229 and missed item): the b73 none line's store_gap said no idea covers labelling texts with their role, which makes the outcome new
- 2026-11-17 b95: optimizer-maps-agent-before-edit (technique) attached from the dsh-harness-evolution repo study; statement unchanged
- 2026-11-23 b177: nudge-provenance-paragraph-cut-forbidden (evidence+) attached from turnstone-memory; statement unchanged
