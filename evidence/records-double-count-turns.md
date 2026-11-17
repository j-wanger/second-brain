---
name: Counting transcript records instead of message ids doubled turn counts
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
In agent session transcripts, counting records instead of API message ids roughly doubles turn counts (one transcript held 1,338 assistant records for 640 ids), and 25 of 150 transcripts compacted, so ignoring compaction overstates carried context.

## Sources
- sources/repos/YawLabs__ctxlint.md: one corpus; the record-to-id ratio comes from one transcript

## History
- 2026-11-17 b108: created from the ctxlint repo study
