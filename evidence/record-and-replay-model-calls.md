---
name: Save every prompt and completion and replay from them
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Save every prompt and completion of a generation step and support rerunning from the recorded completions, so a generated artifact such as a mutant set is fixed and versioned rather than resampled.

## Sources
- notes/items/arxiv-org-abs-2404-09952.md: LLMorpheus --replay, ReplayModel.ts and CachingModel.ts; recorded runs published
- notes/items/gh-neu-se-llmorpheus.md: each mutant records its prompt id, completion id and slot reason
- sources/repos/githubnext__llmorpheus.md: the repo study: ReplayModel maps exact prompt text to the recorded completion, taking model name and temperature from the recorded summary

## History
- 2026-11-16 b25: created from LLMorpheus
- 2026-11-16 b28: Sources line added, from the LLMorpheus repo
- 2026-11-17 b128: Sources line from the LLMorpheus repo study
