---
name: No catalog-copy rewording passed the over-trigger gate
kind: finding
attached_to:
  - {to: recheck-instructions-on-every-release, as: evidence+}
---
On five negative prompts a tool's released catalog copy activated 5/5; three rewordings gave 4/5, 2/5 and 4/5 with discovery kept at 5/5, so none met the 1/20 gate, and the most aligned copy did not do best.

## Sources
- sources/repos/yongjip__mergetrain.md: benchmarks/discovery/pilots/2026-09-04-codex-catalog-trigger-ab.md; small stochastic sample, one model; review agent-assisted, not independent

## History
- 2026-11-18 b164: created from the mergetrain repo study
