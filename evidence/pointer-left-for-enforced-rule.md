---
name: Leave a pointer when a rule moves into a tool
aliases: [rule pointer]
kind: finding
attached_to:
  - {to: knowledge-moves-between-layers, as: evidence+}
---
When a lint rule held a design rule, a one-line pointer to it in docs kept breaks at 0 of 48; dropping the pointer raised cost 13% and loop catches from 45 to 115. Author's own bench, unreplicated.

## Sources
- notes/items/gh-clirimajeti-agent-rules-bench.md: ablation of lint loop with and without a one-line pointer in the loaded file
- notes/items/gh-clirimajeti-codemyrules.md: the README summary of the same ablation: removing the pointer cost 13% more through rework

## History
- 2026-11-16 b5: created from agent-rules-bench
- 2026-11-16 b14: Sources line from codemyrules; statement unchanged
