---
name: Replace source comments with a short written summary of intent before generating tests
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
Strip comments from the method under test and have a model write a one-to-three-sentence summary of its purpose and input format, which replaces them in the test generator's prompt.

## Sources
- notes/items/arxiv-org-abs-2506-02954.md: MutGen extractAndremoveComments.py, section II-C

## History
- 2026-11-16 b50: created from MutGen
