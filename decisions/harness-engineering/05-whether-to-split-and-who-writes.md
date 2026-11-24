---
id: harness-engineering/5
theme: harness-engineering
question: Whether to split, and who writes
status: proposed
ideas:
- agent-as-tool-or-handoff-by-turn-owner
- agent-per-working-copy
- concurrent-agents-conflict-through-reads
- fan-out-only-for-separable-work
- parallel-tasks-collide-in-shared-files
- same-model-swarms-fail-together
- share-full-traces-between-agents
- single-writer-agents
loose:
- agent-as-tool-or-handoff-by-turn-owner
---
**Default:** add a sub-agent only when the work separates: large reads the caller does not need, parts with clear owners, alternatives with selection, or independent checking [[fan-out-only-for-separable-work]]. One agent changes the work; the others review, answer or gather [[single-writer-agents]]. Pass each agent the full trace of earlier actions, not a copied task [[share-full-traces-between-agents]], since rewritten or compressed handoffs deactivated blockers that passing the state directly kept [[ownership-deferral-deactivated-blockers]]. Parallel tasks get their own working copy [[agent-per-working-copy]], keep derived files uncommitted and check the merged result [[parallel-tasks-collide-in-shared-files]]. Copies of one model fail together, so roles add little diversity [[same-model-swarms-fail-together]].
**Why:** each action carries unstated choices; the largest share of failures between two agents came from a wrong model of the partner [[coordination-failure-causes]], and concurrent pull requests often conflict [[agent-prs-overlap-and-conflict]].
**Changes when:** agents act on live shared state: working copies and a clean merge do not settle it, since they conflict through what they read; writers must be coordinated on what each read, while an agent that only reads needs none [[concurrent-agents-conflict-through-reads]].

## History
- 2026-11-23: extracted verbatim from themes/harness-engineering.md section 5; ideas placed by the principles dry run (review/principles/)
