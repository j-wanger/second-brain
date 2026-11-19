---
name: "Build each summary from raw records, not earlier summaries"
aliases: [prior store hidden from the writer, no summary of summaries]
kind: principle
parent: derived-knowledge-checkable-against-origin
theme: agent-memory
hubs:
  - {hub: derived-memory-drifts, role: primary}
relations:
  - {to: append-only-memory, type: supports, why: both stop a writer from compounding its own drift}
  - {to: knowledge-moves-between-layers, type: supports, why: folding without a link back to detail loses it}
---
A writer building new notes reads the raw records, not its own earlier summaries; summarising summaries compounds their errors.

## Implementations
- notes/items/arxiv-org-abs-2605-12978.md: memory-collapse study: letting old abstractions condition new ones cut the score 20 points against a writer that saw only raw trajectories
- notes/items/earendil-com-posts-compaction-in-pi.md: each compaction passes the previous summary into the next summarization, with thinking dropped and tool results cut to 2000 characters (the case to avoid)
- notes/items/gh-stanford-iris-lab-meta-harness.md: the harness optimizer greps every prior candidate's code, scores and full execution traces as files, not a score or summary
- sources/repos/JetBrains-Research__the-complexity-trap.md: its LLM-Summary condenses the oldest 21 turns into a checkpoint conditioned on the previous checkpoint and keeps only the latest, a summary built on a summary (the case to avoid; unmeasured)
- sources/repos/THU-Agent__continual-harness-evolution.md: the AHE evolver must read pre-built failure analyses and fall back to raw traces only rarely (the case to avoid, unmeasured)
- sources/repos/google-research__rrsi.md: RRSI's harness-pattern library warns that a summary of a summary loses the task and says to regenerate the state block from pinned originals (unmeasured)
- sources/repos/google-gemini__gemini-cli.md: Gemini CLI's compression prompt makes each new state snapshot integrate the previous snapshot, folding the old summary in (the case to avoid, unmeasured)
- sources/repos/rsi-gear__gear.md: raw experiment records stay the source of truth and bounded experience cards are derived from them, instead of the optimizing agent rewriting one global memory file (unmeasured)

## History
- 2026-11-15 b2: created from the memory-collapse study as a child of derived-knowledge-checkable-against-origin
- 2026-11-16 s2: hub review v2 applied (signed off): hub derived-memory-drifts
- 2026-11-16 b18: refuse-over-cap-not-truncate (technique) attached from System1-Arena; statement unchanged
- 2026-11-16 b20: refined with How Compaction Works in Pi; statement unchanged
- 2026-11-16 b32: refined with the Meta-Harness repo; statement unchanged
- 2026-11-16 b43: evidence attached from When Do Summaries Become Instructions?; statement unchanged
- 2026-11-16 b52: evidence attached from the failure-memory study; statement unchanged
- 2026-11-16 f-b52: lesson-did-not-beat-transcript detached (verifier b52, log 7865): one summary of a raw record says nothing about summaries of summaries; statement unchanged
- 2026-11-17 b81: never-compact-a-compaction (technique) attached from CliffCompaction; statement unchanged
- 2026-11-17 b96: refined with the complexity-trap repo (case to avoid); statement unchanged
- 2026-11-17 b106: refined with the continual-harness-evolution repo; statement unchanged
- 2026-11-17 b129: refined with the RRSI repo study; statement unchanged
- 2026-11-17 f-b129: Implementations line from the Gemini CLI repo study (verifier b129, log 17830): the forced merge of the previous snapshot is the case to avoid; statement unchanged
- 2026-11-18 f-b153: Implementations line from the Gear repo study, moved from derived-knowledge-checkable-against-origin (verifier b153, log 20396); statement unchanged
