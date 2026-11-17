---
name: A lean compaction with one search recovery beat a larger summary
kind: finding
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: evidence+}
---
On four 500K-token transcripts, a lean compaction plus one search round-trip into the archived history scored 68.3% recall at 49K retained tokens, against 45.8% at 162K for the older compactor and 40.0% for lean alone.

## Sources
- sources/repos/NousResearch__hermes-agent.md: compaction SCORECARD-2026-08-15; 15 questions per transcript, model judge, some arms from earlier question banks

## History
- 2026-11-17 b100: created from the Hermes Agent repo study
