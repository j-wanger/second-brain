---
name: Save every prompt and completion and replay from them
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Save every prompt and completion of a generation step and support rerunning from the recorded completions, so a generated artifact such as a mutant set is fixed and versioned rather than resampled.

## Sources
- notes/items/arxiv-org-abs-2404-09952.md: LLMorpheus --replay, ReplayModel.ts and CachingModel.ts; recorded runs published

## History
- 2026-11-16 b25: created from LLMorpheus
