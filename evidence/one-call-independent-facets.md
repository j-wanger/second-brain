---
name: Judge all facets of a trace in one call, kept independent
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
Judge all facets of a trace in one call: facets are independent, and the model writes a hidden evidence note of at most 25 words before each summary; reject an over-limit transcript without a call, never shortening it per facet.

## Sources
- sources/repos/langfuse__langfuse.md: worker/src/features/topics/models.ts; built-in facets end the first cached prefix (unmeasured)

## History
- 2026-11-18 b138: created from the langfuse repo study
