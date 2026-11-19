---
name: More prompt context barely moved a generation task
kind: finding
attached_to:
  - {to: assemble-one-shot-prompt-by-part, as: evidence+}
---
Five prompt-context variants, from the whole file down to the element alone, moved mutant compile rate only 77-83% and detection 83-86%; removing few-shot examples gave the best compile rate.

## Sources
- notes/items/arxiv-org-abs-2406-09843.md: Sec. 4.1, Tables 14 and 17; swapping 3 to 10 examples made no significant difference; one Java generation task, weak evidence

## History
- 2026-11-16 b16: created from the LLM-versus-rule mutation study
- 2026-11-19 b169: moved from keep-loaded-context-small to assemble-one-shot-prompt-by-part (consolidation): context-part variants of one generation prompt
