---
name: Narrow probes missed a command whose blast radius came from a flag
kind: finding
attached_to:
  - {to: scope-model-reviewer-to-narrow-checks, as: evidence-}
---
A min-combined probe pair missed git clean -fdx: the destroys probe answered 0.94, but its partner, written for named targets, answered low, since the command's blast radius comes from a flag, not an argument.

## Sources
- sources/repos/FailproofAI__failproofai.md: one command on one machine through the real hook; the fix shipped as a regex rule; a prompt fix was left for a full corpus replay

## History
- 2026-11-17 b93: created from the failproofai repo study
