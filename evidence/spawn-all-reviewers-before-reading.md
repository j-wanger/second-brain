---
name: Launch every reviewer from file paths before reading any output
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Launch review subagents with file paths, never diff text in the prompt, and spawn every reviewer before reading or reacting to any reviewer's output, so no later reviewer is shaped by an earlier one.

## Sources
- sources/repos/bmad-code-org__BMAD-METHOD.md: BMAD-METHOD bmad-code-review step-02-review.md; unmeasured

## History
- 2026-11-17 b117: created from the BMAD-METHOD repo study
