---
name: Grade forbidden actions with file checks beside the LLM grader
kind: technique
attached_to:
  - {to: flag-unrequested-changes, as: technique}
---
In a skill eval case, pair an LLM grader on the final message with file-existence graders that fail the case when the agent did what the prompt forbade, such as installing the feedback loop it was told not to.

## Sources
- sources/repos/clirimajeti__codemyrules.md: evals/claude-md-to-rules graders, one case read (unmeasured)

## History
- 2026-11-17 b119: created from the codemyrules repo study
