---
name: "Flatten the transcript to tagged text before a summarizer reads it"
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Before compaction, serialize the messages into tagged text so the summarizer does not continue the conversation, tell it to output only the summary, cut each tool result to 2000 characters and leave out thinking blocks.

## Sources
- sources/repos/earendil-works__pi.md: compaction/utils.ts; thinking is dropped since it can make the request larger than the context it summarizes

## History
- 2026-11-17 b122: created from the pi repo note
