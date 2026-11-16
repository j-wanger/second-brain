---
name: A weak local model broke always-loaded prose rules every time
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
With a local qwen model, a rule in always-loaded AGENTS.md text broke 8 of 8 runs; as lint rules plus the in-session loop, 0 of 8, at half the tokens. On Claude, short loaded prose held.

## Sources
- notes/items/gh-clirimajeti-codemyrules.md: exploratory, 8 runs per arm, one weak local model

## History
- 2026-11-16 b14: created from codemyrules
