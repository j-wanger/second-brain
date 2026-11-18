---
name: A model cache reports zero tokens on a hit
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Wrap the model in a cache keyed on a sha256 of model name, prompt and request options; a cache hit reports zero prompt and completion tokens, so cost accounting counts only real calls.

## Sources
- sources/repos/githubnext__llmorpheus.md: src/model/CachingModel.ts; read, not run

## History
- 2026-11-17 b128: created from the LLMorpheus repo study
