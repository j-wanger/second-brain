---
name: Dropping old tool output alone lost to summary plus search
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Programmatic dropping of old tool output scored 75.5% recall at 115K tokens against 78.9% at 55K for a summary plus one search round-trip; it ranked no better than recency, and the share freed per compaction decayed, 89% to 55%.

## Sources
- sources/repos/NousResearch__hermes-agent.md: compaction SCORECARD-2026-09-19-jev; 3 transcripts, one model answered and judged; one session hit a hard stop once the kept text floor reached the threshold

## History
- 2026-11-17 b100: created from the Hermes Agent repo study
