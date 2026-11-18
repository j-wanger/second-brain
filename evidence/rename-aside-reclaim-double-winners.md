---
name: Rename-aside lock reclaim let several processes win a race
kind: finding
attached_to:
  - {to: concurrent-agents-conflict-through-reads, as: evidence+}
---
With 32 processes over 25 races, reclaiming a stale lock by renaming it aside gave more than one winner in 12 races; a re-check under a second lock gave 0. The rename claims a path, not the state judged stale.

## Sources
- notes/items/gh-vitest-dev-vitest-issues-11901.md: a lock-reclaim measurement the note cites beside Vitest's rename-aside cache cleanup, where a peer can rename away a freshly rebuilt cache (inferred from the code)

## History
- 2026-11-17 b78: created from Vitest issue 11901
- 2026-11-17 f-b78: moved from bind-check-to-hash to the new idea recheck-staleness-under-the-claim (verifier b78, log 11905)
