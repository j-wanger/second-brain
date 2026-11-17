---
name: Dropping editor and search tools for a bare terminal cost weaker models most
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
Giving a minimal coding agent only a terminal, instead of editor and search tools, cost Claude models 4 to 7 points and roughly halved the GPT-4.1 models' scores.

## Sources
- notes/items/arxiv-org-abs-2509-25873.md: Lita-mini variant against default Lita

## History
- 2026-11-17 b74: created from Lita
- 2026-11-17 f-b74: verifier b74 (log 11334): evidence+ on scaffolding-expires-with-the-model removed; removing the tools hurt every model, the strongest too; statement unchanged
