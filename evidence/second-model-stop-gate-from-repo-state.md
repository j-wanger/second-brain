---
name: A second model must answer ALLOW from repo state before the agent may stop
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
At the agent's stop event, a second model verifies edits from repository state, not the agent's claims, and answers ALLOW or BLOCK on its first line; empty output, bad format, errors or timeout block the stop.

## Sources
- notes/items/gh-openai-codex-plugin-cc.md: codex-plugin-cc stop-review-gate-hook.mjs, off by default, unmeasured
- sources/repos/openai__codex-plugin-cc.md: plugins/codex/prompts/stop-review-gate.md and scripts/stop-review-gate-hook.mjs: reviews only the previous turn's edits; a 15-minute timeout or an unexpected answer blocks (unmeasured)

## History
- 2026-11-16 b62: created, from the codex-plugin-cc repo
- 2026-11-18 b146: Sources line from the codex-plugin-cc repo study
