---
name: "Group sampled programs by identical output on generated inputs"
kind: technique
attached_to:
  - {to: coverage-then-selection, as: technique}
---
Have the model write test inputs only, with no expected outputs; run every surviving sample on them, drop error outputs, and group samples whose outputs are identical before selecting.

## Sources
- notes/items/arxiv-org-abs-2502-14382.md: find_concensus_groups; generated_tests_tool_assisted mode
- sources/repos/NovaSky-AI__SkyThought.md: consensus groups by output on each generated input, then a pairwise judge sees code plus execution output

## History
- 2026-11-16 b55: created, from the S* paper note
- 2026-11-17 b100: Sources line from the SkyThought repo study
