---
name: A transcript audit found most tasks of one agent benchmark flawed
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
  - {to: task-instruction-matches-hidden-tests, as: evidence+}
---
A transcript audit of 65 tasks of a terminal-agent benchmark found a problem in 60: 44 were cheatable and 41 graded a rule the instructions did not state, with 242 findings listed.

## Sources
- notes/items/preferencemodel-com-blog-terminal-bench-4-is-saturated.md: Preference Model's audit of Terminal Bench 4; the authors sell training environments, and the internal reviewer used is undescribed; the port's fix states every hidden limit in the instructions

## History
- 2026-11-16 b29: created from the Terminal Bench 4 audit post
- 2026-11-16 f-b29: Sources gloss adds the port's stated-limits fix, moved from repair-tasks-instructions-first (verifier b29, log 3731)
- 2026-11-19 b169: moved from check-the-scoring-instrument to measure-checker-on-a-panel (consolidation): graders passed cheats (under-checking) and punished unstated rules (over-specified) in most audited tasks
- 2026-11-19 b170: also attached to task-instruction-matches-hidden-tests as evidence+ (consolidation): member of the new idea task-instruction-matches-hidden-tests: 41 tasks graded a rule the instruction never stated; the b169 placement on measure-checker-on-a-panel stands
