---
name: A small model labelled agent tool calls close to author labels
status: dropped
kind: finding
attached_to:
  - {to: small-model-for-narrow-helpers, as: evidence+}
---
A 4B-parameter model labelling agent tool calls as Read, Analyze, Search, Edit, Test or Other agreed with the authors' labels 94% of the time.

## Sources
- notes/items/arxiv-org-abs-2610-10610.md: CABRA section 4.2 (Qwen3-4B); the note would use deterministic rules on tool names instead (unmeasured)

## History
- 2026-11-16 b63: created from CABRA
- 2026-11-17 f-b63: dropped (verifier b63, log 9807): an offline analysis labeller with no larger-model baseline shows neither little loss against a main agent's model nor a helper serving a main agent; no other idea it supports
