---
name: Serve side effects from cassettes and treat misses as evidence
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
In replays, serve side-effecting tools from recorded cassettes; a miss whose side effect is not a read is logged as an unexpected call, blocked if hard-class, and fed to the deterministic diff as evidence.

## Sources
- sources/repos/lloydjf__ratchet.md: ratchet/mocktools/unexpected.py and ADR 0005; reversible writes get a synthetic success (unmeasured)

## History
- 2026-11-18 b138: created from the Ratchet repo study
