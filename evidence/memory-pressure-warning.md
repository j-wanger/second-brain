---
name: Warn the agent before its context fills
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
aliases: [memory-pressure alert]
---
Past a context-use threshold the agent is warned and writes down what it must keep.

## Sources

- notes/items/arxiv-org-abs-2310-08560.md: MemGPT inserts a memory-pressure warning at ~70% of the window, flushes at 100%
- sources/repos/eous__turnstone-memory.md: a soft threshold asks for goal and next steps; further work or a hard ceiling compacts
- sources/repos/garrytan__gbrain.md: also fires on fast growth; only if the save tool is callable
- notes/items/gh-garrytan-gbrain.md: gbrain adds one notice at 80% of the window to save what matters before compaction, at most once per compaction segment; unmeasured
- notes/items/gh-openclaw-openclaw.md: OpenClaw runs a silent turn before compaction asking the agent to append new facts to the daily note; replayed paragraphs rejected by an exact-text check
- sources/repos/UKGovernmentBEIS__inspect_ai.md: Inspect compaction warns at 0.9 of the compaction threshold (default 0.9 of the window), asking for brief synthesized notes, not raw tool output; saved content is later stripped from the memory call arguments
## History
- 2026-11-15 b1: created from MemGPT
- 2026-11-15 b2: relation added to checkpoint-at-milestones (partial overlap)
- 2026-11-15 s1: placed under new parent persist-state-before-context-loss; overlap with checkpoint-at-milestones dropped; project content moved to consumption layer
- 2026-11-16 s2: moved from concepts/ to evidence/ as a technique attached to persist-state-before-context-loss (hub review v2, signed off); hub links and concept relations dropped
- 2026-11-16 b31: Sources line from OpenClaw; statement unchanged
- 2026-11-16 b60: Sources line from gbrain; statement unchanged
- 2026-11-17 b107: Sources line from the Inspect repo
- 2026-11-17 b123: Sources line from the turnstone-memory repo study
- 2026-11-17 b126: Sources line added from the gbrain repo study
- 2026-11-17 m-b123: merge repair, body over cap after b123 and b126 each added a Sources line; statement tightened, b126 gbrain line cut to what the earlier gbrain line lacks
- 2026-11-17 f-b123: turnstone-memory line corrected (verifier b123, log 17168): compaction follows further work past the advisory or a hard ceiling, not only the ceiling; written short to stay within the 150-word cap
- 2026-11-17 f-m-b123: verifier m-b123 (log 17640) asked to restore the b126 gbrain line verbatim; restored, the body is 162 words (cap 150), so the cut line stays pending an owner ruling
