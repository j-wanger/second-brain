---
name: Collapse older tool observations to one-line stubs
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Replace every tool observation older than the last few turns with a one-line stub saying how many lines were omitted, always keeping the task and every reasoning and action message.

## Sources
- notes/items/arxiv-org-abs-2405-15793.md: history_processors.py DefaultHistoryProcessor; window of the last five observations (ablation: full history 15.0%, last five 18.0%)
- notes/items/arxiv-org-abs-2508-21433.md: SWE-agent LastNObservations, about 50 deterministic lines; M=10 chosen by ablation
- notes/items/gh-jetbrains-research-the-complexity-trap.md: LastNObservations in history_processors.py, upstream SWE-agent code; tags can force-keep or force-drop one output; n: 10
- notes/items/gh-swe-agent-swe-agent.md: LastNObservations never removes the first observation; tags force keep or remove; elision breaks prompt caching
- sources/repos/JetBrains-Research__the-complexity-trap.md: LastNObservations keeps the last 10 observations, replaces older ones with an omitted-line count, never removes the first; polling keeps the cache prefix
- sources/repos/SWE-agent__SWE-agent.md: LastNObservations, 5 in the original paper; the authors say most current models fit enough context that it is often not needed
- sources/repos/pepealonso95__TDAD.md: TDAD masking variant keeps the last 4 turn pairs in full, stubs older outputs with line count and return code, and past 10 pairs replaces the oldest with a command summary

## History
- 2026-11-16 b49: created from SWE-agent
- 2026-11-16 m-b47: merged mask-old-observations (b50), the same SWE-agent observation-masking technique seen from a second paper; statement widened from 'last five' to cover both window sizes
- 2026-11-16 b53: Sources line from the Complexity Trap repo
- 2026-11-16 f-m-b47: 2405-15793 Sources line keeps its window of the last five and the ablation figures (verifier m-b47, log 7537): the merge widened the statement and dropped the source's only number
- 2026-11-16 b60: Sources line from the SWE-agent repo study; statement unchanged
- 2026-11-17 b96: Sources line from the complexity-trap repo
- 2026-11-17 b104: Sources line from the SWE-agent repo study
- 2026-11-18 b148: Sources line from the TDAD repo study
