---
name: Tokenizers of two vendors counted one prompt 1.6x apart
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
One vendor's tokenizer counted the same prompt as about 1.6 times as many tokens as another's, so token counts do not compare cost across vendors.

## Sources
- sources/repos/ironbee-ai__code-review-benchmarks.md: docs/LESSONS.md; models and versions not named

## History
- 2026-11-17 b133: created from the code-review-benchmarks repo study
