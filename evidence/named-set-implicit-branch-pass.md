---
name: Review pass for unhandled members of a fixed set
kind: technique
attached_to:
  - {to: scope-model-reviewer-to-narrow-checks, as: technique}
---
Give a code reviewer a named pass for diffs that special-case some members of a fixed set (enum, status code, sentinel, flag) and leave the rest as silent implicit branches.

## Sources
- sources/repos/bmad-code-org__BMAD-METHOD.md: BMAD-METHOD Edge Case Hunter review prompt

## History
- 2026-11-17 b117: created from the BMAD-METHOD repo study
