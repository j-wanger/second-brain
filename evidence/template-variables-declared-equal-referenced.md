---
name: "A prompt template's referenced variables must equal its declared ones"
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Keep prompt templates as files and check them at load and render: the variables a template references must equal its declared set, and rendering with any missing or extra variable raises an error.

## Sources
- sources/repos/se2p__pynguin.md: Pynguin large_language_model/prompts/prompt.py; unmeasured

## History
- 2026-11-18 b154: created from the Pynguin repo study
