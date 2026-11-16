---
name: Register judge prompts by name and never edit them in place
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Register each monitor or judge prompt under a name and never edit it in place; a change is a new name (V3, V4, v5), so every scored corpus stays tied to the exact prompt text.

## Sources
- notes/items/gh-metr-inspect-agents.md: METR's action monitor prompt registry; unmeasured
- notes/items/gh-qybaihe-mu.md: mu's golden files generated from fixed inputs fail a test on any wording or policy change until the spec version is bumped

## History
- 2026-11-16 b22: created from METR inspect-agents
- 2026-11-16 b38: Sources line from mu
