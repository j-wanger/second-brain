---
name: Ask for the files to edit until the set stops changing
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Before editing, ask the model only which files must change, load exactly those, and ask again until the set it names equals the set in context or the reflection budget runs out.

## Sources
- sources/repos/Aider-AI__aider.md: context_coder.py and context_prompts.py; the mode never returns code; unmeasured

## History
- 2026-11-17 b87: created from the aider repo note
