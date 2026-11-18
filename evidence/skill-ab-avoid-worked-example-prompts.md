---
name: In a skill A/B, never test on prompts the skill spells out
kind: technique
attached_to:
  - {to: holdout-matches-the-claim, as: technique}
---
When comparing answers with a skill prepended and without it, never reuse a prompt the skill body spells out as an example: the with-skill lane already holds the answer, wins on recall and says nothing about unseen phrasing.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: evals/README.md (unmeasured)

## History
- 2026-11-18 b135: created from the KiroCrew repo study
