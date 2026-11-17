---
name: The agent stops only through complete, blocked or wait tools carrying the goal id
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
The agent ends a goal only by calling a complete, blocked or wait tool with the current goal id, which guards against stale turns; blocked is accepted only after the same blocker recurs for three turns, with evidence.

## Sources
- notes/items/gh-narumiruna-pi-extensions.md: pi-goal tools.ts (unmeasured)

## History
- 2026-11-16 b53: created from pi-extensions
