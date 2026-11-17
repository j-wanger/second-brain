---
name: Answer a references query with the symbols that use the target
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Map each raw reference location to the symbol that contains it, and return which functions use the target plus a short snippet, not a list of file and line locations.

## Sources
- notes/items/gh-oraios-serena.md: request_referencing_symbols in src/solidlsp/ls.py (unmeasured)

## History
- 2026-11-16 b53: created from Serena
