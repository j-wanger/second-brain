---
name: Drop tools unused for a few tasks, restore all periodically
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Protect core shell and file tools; drop other tools after 3 tasks unused, and restore the full catalog every 5 tasks to re-audit.

## Sources
- notes/items/arxiv-org-abs-2610-22732.md: toolprune/; an LLM judge can also drop tools
- notes/items/gh-microsoft-tokeneconomizer.md: the released code differs from the paper: a tool unused over 10 prompts across 2+ sessions, or over 5 sessions, goes into the agent's deny settings, applied only after 60 idle minutes so the prompt cache is not broken

## History
- 2026-11-16 b30: created from TokenEconomizer
- 2026-11-16 f-b53: Sources line from the TokenEconomizer repo (verifier b53, log 8002), replacing prune-tools-when-cache-idle; its thresholds differ from the paper's
