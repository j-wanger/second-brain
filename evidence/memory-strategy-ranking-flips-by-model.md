---
name: The best memory strategy changed with the model
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
Sonnet scored 44.7% with RAG and 14.0% with full context, 63% of its full-context answers being refusals; Gemini 2.5 Flash went the other way, 56% against 70%, on only 100 questions with no test.

## Sources
- notes/items/arxiv-org-abs-2606-29914.md: MemDelta Table 4; the note flags the flip as weak: it rests on refusals and an untested 100-question sample, and the refusal share is of queries, not errors

## History
- 2026-11-16 b11: created from MemDelta; refusals counted apart from wrong answers are part of this finding
