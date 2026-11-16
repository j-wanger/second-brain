---
name: A rule checked on each edit beats a rule the agent can miss
aliases: [lint loop, rules into tools]
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
A rule in docs the agent could miss broke 17 of 56 runs; as a lint check fed back after edits, 0 of 56 at 14% lower cost. Short always-loaded prose held 32 of 32. Author's bench, unreplicated.

## Sources
- notes/items/gh-clirimajeti-agent-rules-bench.md: arms place one rule in a linked doc, long docs, the always-loaded file, a lint loop, or lint plus a pointer
- notes/items/gh-clirimajeti-codemyrules.md: the same bench as summarised in the tool's README: buried or linked prose broke 17 of 56 runs, lint rule plus loop 0, at 14% lower cost (exploratory)

## History
- 2026-11-16 b5: created from agent-rules-bench
- 2026-11-16 b14: Sources line from codemyrules; statement unchanged
