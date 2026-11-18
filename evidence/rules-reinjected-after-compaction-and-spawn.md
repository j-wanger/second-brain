---
name: Re-inject the rule block after compaction and into every sub-agent
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Re-inject the full rule block after context compaction, and append it to every sub-agent prompt, because the parent's prompt context does not reach sub-agents.

## Sources
- notes/items/gh-jisuzzzz-haechi.md: hooks/claude/register.ts
- notes/items/gh-obra-superpowers.md: the pi port re-injects the bootstrap skill after a compaction event; no sub-agent step stated
- notes/items/arxiv-org-abs-2604-03515.md: Codex CLI reinjects the initial context at a fixed position after compaction; no sub-agent step stated
- sources/repos/aerovato__operator-memory.md: packages/claude-code/src/register.ts prepends the memory preamble to every spawned agent's prompt

## History
- 2026-11-16 b45: created from the haechi study
- 2026-11-16 b57: Sources line from Superpowers
- 2026-11-17 b80: Sources line from the scaffold taxonomy
- 2026-11-17 b110: Sources line from the operator-memory repo study
- 2026-11-17 b134: Sources line from the haechi repo study
- 2026-11-18 f-b134: jisuzzzz__haechi line removed (verifier b134, log 18406): the same file of the same repository is cited twice; the item was created from the haechi study in b45
