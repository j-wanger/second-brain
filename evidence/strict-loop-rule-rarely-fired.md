---
name: A strict identical-call loop rule rarely fired on real transcripts
kind: finding
attached_to:
  - {to: thresholds-need-provenance, as: evidence+}
---
Over 19,625 tool calls in 400 local transcripts, blocking the third identical call, reset by any non-read call, would have fired twice; a replay of 14,663 calls, never. Reset only by edits, it fired 71 times in 200 transcripts.

## Sources
- sources/repos/RyanAlberts__best-of-Agent-Harnesses.md: runaway-guard how-it-decides.md calibration; one author's transcripts, no labels of true loops; alternating call patterns are never caught

## History
- 2026-11-17 b103: created from the best-of-Agent-Harnesses repo study
