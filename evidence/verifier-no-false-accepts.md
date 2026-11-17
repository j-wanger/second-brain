---
name: A claim verifier accepted none of 475 known-false claims
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
On its known-false panel, a deterministic claim verifier reported 0 false accepts out of 475 known-false claims.

## Sources
- notes/items/gh-2akouwu-reverify.md: self-reported in the README, not rerun
- sources/repos/2akouwu__reverify.md: BENCHMARK.md; also 0 of 2,007 pooled across four platforms; known-false claims are controlled mutations built by the benchmark

## History
- 2026-11-16 b44: created from the reverify repo; a checker measured on a false-claim panel
- 2026-11-17 b86: Sources line from a second reverify note
