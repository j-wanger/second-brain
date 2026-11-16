---
name: Chunk long transcripts for a judge, repeating the task in each chunk
kind: technique
attached_to:
  - {to: reading-is-a-stage, as: technique}
---
Split a long transcript for a model judge into chunks of about 150k characters, repeat the first 5 messages in each so the judge always sees the task, and take the run score as the max over chunks.

## Sources
- notes/items/gh-metr-inspect-agents.md: METR scanners' chunking.py; the note infers max over chunks biases toward false positives on long runs

## History
- 2026-11-16 b22: created from METR inspect-agents
