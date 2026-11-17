---
name: A code REPL over a query facade lets the agent chain queries
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Offer one tool that runs code against a facade over the code-query operations, with persistent variables, so the agent chains and filters queries in code instead of one tool call per step.

## Sources
- notes/items/gh-oraios-serena.md: src/serena/tools/repl_tools.py, optional in v2 (unmeasured)

## History
- 2026-11-16 b53: created from Serena
