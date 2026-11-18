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
- sources/repos/microsoft__TiCoder.md: src/query_chat_model.py caches every response keyed on prompt, sample count, temperature, max tokens and model, so ranking and pruning settings are re-swept from recorded completions
- sources/repos/microsoft__codamosa.md: pynguin/generator.py appends every completion to a generations file, and a file-backed mock model replays it, so runs reproduce without API access or a retired model
- sources/repos/se2p__pynguin.md: request.py caches responses under a SHA-256 of the full request; unmeasured

## History
- 2026-11-16 b25: created from LLMorpheus
- 2026-11-16 b28: Sources line added, from the LLMorpheus repo
- 2026-11-17 b128: Sources line from the LLMorpheus repo study
- 2026-11-18 b141: Sources line from the TiCoder repo study
- 2026-11-18 b141: Sources line from the CodaMosa repo study
- 2026-11-18 b143: Sources line from the neu-se llmorpheus repo study
- 2026-11-18 f-b143: neu-se__llmorpheus line removed (verifier b143, log 19414): the same repository's same claim is already cited on this item (ReplayModel.ts and CachingModel.ts already cited)
- 2026-11-18 b154: Sources line from the Pynguin repo study; statement unchanged
