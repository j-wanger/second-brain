---
name: Memory kept across sessions can raise task outcomes, credited to the whole system
aliases: [whole-system memory gain, cross-session memory gain]
kind: principle
parent: null
hubs:
  - {hub: memory-recall-misses, role: primary}
  - {hub: unattributed-results, role: also}
relations:
  - {to: ablation-ladder, type: borrows_from, why: "crediting one memory rule needs an arm that removes only that rule"}
  - {to: note-is-a-bet, type: contrasts, why: "that idea says which notes to keep; this one says only that a kept memory can move task outcomes at all"}
status: dropped
demoted_to: memory-can-raise-task-outcomes
---
Memory an agent keeps across sessions can raise its task outcomes, not only its recall. Without an ablation, credit a gain to the memory system as a whole, not to any one of its rules.

## Implementations
- notes/items/docs-github-com-en-copilot-concepts-agents-copilot-memory.md: a vendor reports merge rate and review approval rising with cited, voted, expiring memory; no arm isolates expiry, voting or citation checks
- notes/items/gh-thedotmack-claude-mem.md: an observer model compresses each session's tool calls into typed records injected at the next session start; no eval checks that later work improves (unmeasured)
- notes/items/liao-gg-blog-agents-dont-need-memory.md: the author argues memory benchmarks of conversational recall test trivia, and the right test is a long-horizon software task benchmark (unmeasured)

## History
- 2026-11-16 f-b31: created (verifier b31, log 4043): the b31 store_gap said no idea covers a whole-system memory gain; cited-memory-raised-merge-rate moved here from note-is-a-bet
- 2026-11-16 b52: evidence attached from Skill Dreaming; statement unchanged
- 2026-11-16 b52: evidence attached from the failure-memory study; statement unchanged
- 2026-11-16 b61: refined with claude-mem; statement unchanged
- 2026-11-16 b61: refined with Liao's agent-memory post; statement unchanged
- 2026-11-17 b72: fix-cards-raised-every-backbone and governed-cards-beat-raw-fix-records (evidence+) attached from MemGovern; statement unchanged
- 2026-11-17 b75: evidence attached from ExLabel; statement unchanged
- 2026-11-18 c: demoted to technique memory-can-raise-task-outcomes on ablation-ladder: owner accepted in chat 2026-11-18 (consolidation, governing-level test)
