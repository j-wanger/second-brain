---
name: A waiting tool prints a state line only when it changes
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
A tool that waits on behalf of an agent prints a state line only when the state changes, so a long wait costs the agent a few lines of context.

## Sources
- notes/items/gh-prime-radiant-inc-shepherd-pr.md: pr-settle.py; unmeasured

## History
- 2026-11-16 b38: created from shepherd-pr
- 2026-11-18 b149: Sources line from the shepherd-pr repo study
- 2026-11-18 f-b149: verifier b149 (log 19962): the b38 shepherd-pr note already cites pr-settle.py for this technique; the earlier note on the same repository already holds this on the item, so one repository was cited twice; prime-radiant-inc__shepherd-pr line removed; statement unchanged
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): waiting tool output shaped for the agent
