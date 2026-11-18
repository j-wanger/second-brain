---
name: Shorter skill descriptions shifted automatic skill selection both ways
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Across nine prompts on Codex CLI 0.166.0, shortened skill descriptions improved selection in three cases but loaded extra skills for setup and missed a custom review panel; on Claude Code no skill was invoked implicitly.

## Sources
- sources/repos/google__elephant-goldfish-model.md: docs/verification/skill-discovery-316.md; one session and one run per case, two cases flagged for repetition, the change withdrawn

## History
- 2026-11-17 b129: created from the Elephant-Goldfish repo study
