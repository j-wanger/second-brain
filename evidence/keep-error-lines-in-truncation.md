---
name: Keep error lines when truncating output for review
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
When compressing transcripts for a model reviewer, cut tool outputs over 60 lines to the first 20 and last 20, plus every middle line containing Traceback or Error:.

## Sources
- sources/repos/hyang0129__onlycodes.md: swebench/analyze/compress.py (unmeasured)

## History
- 2026-11-17 b131: created from the onlycodes repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to assemble-one-shot-prompt-by-part (consolidation): per-output cut of one reviewer input
- 2026-11-19 f-b169: verifier b169 (log 22646): moved from assemble-one-shot-prompt-by-part to reduce-bulky-input-before-the-model-reads-it (technique): keeping edges plus error lines of bulky tool output is that idea's statement
