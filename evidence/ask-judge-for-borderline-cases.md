---
name: Ask the judge for borderline cases to sharpen a vague rubric
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
Besides the normal judge prompt, run a second prompt that asks for borderline examples rather than certain matches, so a human reviewing them can make a vague rubric sharper.

## Sources
- notes/items/gh-transluceai-docent.md: Docent RUBRIC_MAX_RECALL_PROMPT; read, not run

## History
- 2026-11-16 b24: created from Docent
- 2026-11-17 b107: Sources line from the Docent repo study
- 2026-11-17 f-b107: Docent repo-study Sources line removed (verifier b107, log 15318): the b24 line already cites the same repository's RUBRIC_MAX_RECALL_PROMPT; earlier History line kept
