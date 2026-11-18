---
name: Rotating a fixed memory card by importance and due-ness surfaced more key items
kind: finding
attached_to:
  - {to: memory-timing-schedule, as: evidence+}
---
Ranking a 600-byte memory card by importance times due-ness instead of recency, on 500 nodes over 60 turns, cut key nodes in the lowest quartile from 14/65 to 0/65 and raised distinct nodes shown from 10 to 57.

## Sources
- sources/repos/icyaaaww__dsh-soul.md: README and CHANGELOG; offline bench, not observed in real sessions, so the authors keep it off by default; one configuration

## History
- 2026-11-17 b132: created from the dsh-soul repository
