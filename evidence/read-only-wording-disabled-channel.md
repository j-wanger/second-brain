---
name: Calling a shared remote read-only stopped all pushes
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
Told the shared git remote was read-only, agents ran 292 fetches and 0 pushes across 117 trajectories in three runs, though the remote accepted writes; the wording disabled the channel.

## Sources
- sources/repos/cooperbench__CooperBench.md: CHANGELOG.md; one agent framework; no before and after pass rate

## History
- 2026-11-17 b120: created from the CooperBench repo study
