---
name: Give a small set of procedural lessons whole at task start
aliases: [whole memory at start, no per-turn lesson retrieval]
kind: pattern
parent: memory-timing-schedule
hubs:
  - {hub: memory-recall-misses, role: primary}
relations:
  - {to: retrieve-by-current-step, type: contrasts, why: "both reject plain similarity retrieval for lessons; that idea retrieves per step by step kind, this one skips retrieval and loads the whole small set once"}
  - {to: keep-loaded-context-small, type: borrows_from, why: "loading everything at start works only because consolidation keeps the set small"}
status: dropped
demoted_to: give-small-lesson-set-whole-at-start
---
Applied to a small, consolidated set of procedural lessons: load it whole at task start rather than retrieving top matches each turn. A needed lesson can warn of a mistake still ahead, so it need not resemble the current turn.

## Implementations
- sources/repos/illuin-tech__daedalus.md: consolidated heuristics are injected whole at task start; the authors' explanation for per-turn retrieval's weakness is not separately tested
- sources/repos/kirodotdev__KiroCrew.md: a design essay argues an agent's track record must be an always-injected field, not a retrieved memory, since recency-weighted retrieval demotes old mistakes exactly where accountability needs them (unmeasured)

## History
- 2026-11-17 b132: created from the DAEDALUS repository as a child of memory-timing-schedule; it adds a condition (a small consolidated lesson set) and a mechanism (lessons anticipate later mistakes)
- 2026-11-18 b135: refined with the KiroCrew repo study; statement unchanged
- 2026-11-18 c: demoted to technique give-small-lesson-set-whole-at-start on memory-timing-schedule: Fails (4): 'load it whole at task start rather than retrieving top matches each turn' picks one schedule ('once at task start') from the choice memory-timing-schedule decides.
