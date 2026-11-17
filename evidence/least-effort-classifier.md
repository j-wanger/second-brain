---
name: A decision model picks the least thinking effort per request
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Before each request, have a decision model classify it into a thinking-effort level, from off to max, told to choose the least effort that can reliably handle it.

## Sources
- sources/repos/aaif-goose__goose.md: ops_auto_effort.rs; unmeasured

## History
- 2026-11-17 b109: created from the goose repo study
