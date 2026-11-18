---
name: Whole-file read output ran about 13.5 tokens per line
kind: finding
attached_to:
  - {to: calibrate-token-estimates-on-gated-content, as: evidence+}
---
Across 739 whole-file reads in 149 transcripts, read output with line-number prefixes ran a median 13.5 tokens per line, so a 4,000-token threshold is about 300 lines; a chars/4 estimate gave 12.2 tokens per line.

## Sources
- sources/repos/YawLabs__ctxlint.md: one transcript corpus; proxy tokenizer counts, which can differ from the model's tokenizer by about 10-20% on prose

## History
- 2026-11-17 b108: created from the ctxlint repo study
- 2026-11-17 f-b108: moved from keep-loaded-context-small to the new idea calibrate-token-estimates-on-gated-content (verifier b108, log 15467): a tokens-per-line calibration gives no support to keeping loaded context small, and the store_gap said no idea covered it
