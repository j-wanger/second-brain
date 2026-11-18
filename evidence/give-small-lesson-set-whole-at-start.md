---
name: "Give a small set of procedural lessons whole at task start"
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
Load it whole at task start rather than retrieving top matches each turn. A needed lesson can warn of a mistake still ahead, so it need not resemble the current turn.

## Sources
- sources/repos/illuin-tech__daedalus.md: consolidated heuristics are injected whole at task start; the authors' explanation for per-turn retrieval's weakness is not separately tested
- sources/repos/kirodotdev__KiroCrew.md: a design essay argues an agent's track record must be an always-injected field, not a retrieved memory, since recency-weighted retrieval demotes old mistakes exactly where accountability needs them (unmeasured)

## History
- 2026-11-18 c: demoted from idea give-small-lesson-set-whole-at-start: Fails (4): 'load it whole at task start rather than retrieving top matches each turn' picks one schedule ('once at task start') from the choice memory-timing-schedule decides.
