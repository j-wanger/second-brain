---
name: Pause an autonomous loop on simple no-progress counts
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Pause an autonomous goal loop after 25 automatic responses, or after 3 runs with no tool call, as a cheap deterministic no-progress stop.

## Sources
- notes/items/gh-narumiruna-pi-extensions.md: pi-goal runtime.ts; the defaults are unmeasured

## History
- 2026-11-16 b53: created from pi-extensions
