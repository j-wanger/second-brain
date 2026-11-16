---
name: Rule-file layout does not move adherence; task and session length do
aliases: [CLAUDE.md layout study]
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
  - {to: keep-loaded-context-small, as: evidence-}
---
One loaded rule was followed 60-68% at any file size (25-500 lines), position, split or conflict; 0% without it. Task mattered more (82-84% small tasks, 45% refactor), and each extra function in a session cut compliance odds about 5.6%.

## Sources
- notes/items/arxiv-org-abs-2605-10039.md: 24 layout conditions by 50 runs, one marker rule scored on the AST; single author, one-turn sessions

## History
- 2026-11-16 b5: created from the factorial rule-file study; limits keep-loaded-context-small because file size up to 500 lines did not lower adherence
