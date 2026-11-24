---
name: "Turning off a world-drift check raised recall but also false blocks"
kind: finding
attached_to:
  - {to: world-drift-check-before-regression, as: mixed}
---
In a live pilot of 35 labelled skill edits, turning off the world-drift check raised regression recall from 0.80 (20/25) to 1.00, but drift accuracy fell from 1.00 (2/2) to 0.00 and false blocks rose from 0.00 to 0.10 (1/10).

## Sources
- sources/repos/lloydjf__ratchet.md: only 2 world-drift edits; judge-only arms re-judge the same replays; synthetic tasks and model-injected regressions; no human reviews recorded

## History
- 2026-11-23 b177: created from Ratchet note item 15 (measurement lens)
