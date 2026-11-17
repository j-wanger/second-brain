---
name: Diff CI config key by key and flag new relaxations
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Parse workflow and tool configs on both sides of a change and compare key by key; flag only new relaxations: continue-on-error, if false, a removed check step or job, a run line newly ending in || true, lowered thresholds.

## Sources
- notes/items/gh-mykytastel-repopilot.md: RepoPilot's gate-relaxation scan; a step counts as a check when its label holds a word from a fixed list, which may be noisy (inferred)

## History
- 2026-11-16 b46: created from RepoPilot
