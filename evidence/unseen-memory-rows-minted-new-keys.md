---
name: Past its prompt cap, a growing memory minted new keys instead of updating
kind: finding
attached_to:
  - {to: evaluate-memory-over-time, as: evidence+}
  - {to: note-is-a-bet, as: evidence+}
---
A semantic memory that consolidation only added to outgrew its 64 KiB prompt table, which showed the newest 361 of 9,953 rows (3.6%); the model could not update unseen rows and minted new keys: 8,523 creates against 120 deletes.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: rfc-memory-hygiene.md; one developer host; draft RFC; about 65% of project rows looked like one-off work state by a heuristic

## History
- 2026-11-18 b135: created from the KiroCrew repo study
