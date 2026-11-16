---
name: Drop tools unused for a few tasks, restore all periodically
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Protect core shell and file tools; drop other tools after 3 tasks unused, and restore the full catalog every 5 tasks to re-audit.

## Sources
- notes/items/arxiv-org-abs-2610-22732.md: toolprune/; an LLM judge can also drop tools

## History
- 2026-11-16 b30: created from TokenEconomizer
