---
name: Halve per-event excerpts to fit compaction input, and flag the cut
kind: technique
attached_to:
  - {to: assemble-one-shot-prompt-by-part, as: technique}
---
When the events to summarise exceed the budget, halve each event's excerpt size, from 32_768 bytes down to a floor of 256, and flag the omission with its event IDs so the summary carries the warning.

## Sources
- sources/repos/omnara-ai__omnara.md: internal/compaction/excerpt.go and prompts.go (unmeasured)

## History
- 2026-11-18 b145: created from the Omnara repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to assemble-one-shot-prompt-by-part (consolidation): per-event excerpt budget of one summarizer call
