---
name: Record whether compaction fired in each run
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Record per run whether compaction fired, how many times, and the summary text. A compacted run is a different treatment, so stratify comparisons on it or size the context to avoid it.

## Sources
- notes/items/alignment-openai-com-misalignment-reports-self-generated-prompt-injections-in-co.md: the note's proposal; the session file already holds the compaction entries

## History
- 2026-11-16 b15: created from OpenAI's compaction-summary misalignment reports
