---
name: Replace source comments with a short written summary of intent before generating tests
status: dropped
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
Strip comments from the method under test and have a model write a one-to-three-sentence summary of its purpose and input format, which replaces them in the test generator's prompt.

## Sources
- notes/items/arxiv-org-abs-2506-02954.md: MutGen extractAndremoveComments.py, section II-C

## History
- 2026-11-16 b50: created from MutGen
- 2026-11-16 f-b50: dropped (verifier b50, log 7410): not a technique of checker-sees-intent-not-code; no idea covers test-generator prompt design (store_gap)
