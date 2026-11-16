---
name: More prompt context barely moved a generation task
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Five prompt-context variants, from the whole file down to the element alone, moved mutant compile rate only 77-83% and detection 83-86%; removing few-shot examples gave the best compile rate.

## Sources
- notes/items/arxiv-org-abs-2406-09843.md: Sec. 4.1, Tables 14 and 17; swapping 3 to 10 examples made no significant difference; one Java generation task, weak evidence

## History
- 2026-11-16 b16: created from the LLM-versus-rule mutation study
