---
name: Input length alone hurt small open models despite verified retrieval
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
  - {to: measure-effective-context-length, as: evidence+}
---
With retrieval verified, padding alone cut open 7-8B models: Llama VarSum fell 59 points at 7,500 essay tokens while retrieval fell 8; masked padding at 30K cut 50 points; evidence placed before the question still lost up to 20.

## Sources
- notes/items/arxiv-org-abs-2510-05381.md: sections 3-4, Table 3; perfect retrieval verified only for the two open models; no mechanism shown; masked tokens may still shift position ids

## History
- 2026-11-16 b58: created from "Context Length Alone Hurts LLM Performance Despite Perfect Retrieval"
- 2026-11-18 f-assess: attached to measure-effective-context-length as evidence+ (assessment item 2); open 7-8B models lost up to 59 points as padding grew to 7,500-30K tokens, far inside their windows; existing attachments kept, as the finding still bears on them
