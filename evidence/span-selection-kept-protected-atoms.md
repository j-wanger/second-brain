---
name: Span selection kept negations and thresholds that a token-level compressor dropped
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
At equal token counts, knowledge-aware span selection beat LLMLingua-2 on keeping protected atoms such as negations, gates and thresholds by +0.115 lenient and +0.199 strict, in 8 of 8 cells.

## Sources
- sources/repos/intel__dokimi.md: docs/skill-novelty-evidence.md; effective n is four artifacts; retention only, not behaviour; scored by the study's own oracle

## History
- 2026-11-17 b132: created from the dokimi repository
