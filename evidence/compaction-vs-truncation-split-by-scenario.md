---
name: Neither compaction nor truncation won across safety scenarios
kind: finding
attached_to:
  - {to: learn-the-context-policy, as: evidence+}
---
Under context padding, safety violation was S1 56% padded, 0% compaction, 26% truncation; S2 70% padded, 54% compaction, 38% truncation. Compaction beat truncation on S1, truncation won on S2.

## Sources
- notes/items/arxiv-org-abs-2606-19380.md: Table 1; mostly synthetic transcripts, run on Inspect AI with custom prompts

## History
- 2026-11-17 b73: created from ClayBuddy; a fixed policy loses on some scenario
