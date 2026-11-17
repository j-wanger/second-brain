---
name: Ask the judge for borderline cases to sharpen a vague rubric
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
Besides the normal judge prompt, run a second prompt that asks for borderline examples rather than certain matches, so a human reviewing them can make a vague rubric sharper.

## Sources
- notes/items/gh-transluceai-docent.md: Docent RUBRIC_MAX_RECALL_PROMPT; read, not run
- sources/repos/TransluceAI__docent.md: second study of the repo: rubric.py max_recall switches to RUBRIC_MAX_RECALL_PROMPT and labels results near misses

## History
- 2026-11-16 b24: created from Docent
- 2026-11-17 b107: Sources line from the Docent repo study
