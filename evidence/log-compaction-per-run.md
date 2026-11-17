---
name: Record whether compaction fired in each run
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Record per run whether compaction fired, how many times, and the summary text. A compacted run is a different treatment, so stratify comparisons on it or size the context to avoid it.

## Sources
- notes/items/alignment-openai-com-misalignment-reports-self-generated-prompt-injections-in-co.md: the note's proposal; the session file already holds the compaction entries
- notes/items/earendil-com-posts-compaction-in-pi.md: the note's proposal: pin compaction settings per run and count compaction entries and tokensBefore from the session file, since per-model overrides move the trigger silently
- notes/items/gh-qin-sor-agent-context-lab.md: a token estimate undercounted Chinese threefold, so compaction never fired and the study measured nothing; the note says such runs should be flagged, not scored
- notes/items/arxiv-org-abs-2610-31778.md: if a run never crosses the compaction threshold, a compaction feature cannot matter; count compaction events per run before spending on such features (the note's proposal)

## History
- 2026-11-16 b15: created from OpenAI's compaction-summary misalignment reports
- 2026-11-16 b20: Sources line from How Compaction Works in Pi
- 2026-11-16 b32: Sources line added, from agent-context-lab
- 2026-11-16 b63: Sources line from the compaction-friendly benchmarks paper
