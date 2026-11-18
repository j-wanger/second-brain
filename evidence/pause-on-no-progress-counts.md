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
- 2026-11-18 b143: Sources line from the pi-extensions repo study
- 2026-11-18 f-b143: narumiruna__pi-extensions line removed (verifier b143, log 19382): the same repository's same claim is already cited on this item (gh-narumiruna-pi-extensions)
