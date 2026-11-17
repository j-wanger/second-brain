---
name: "Write inputs that split two programs, run both, judge the outputs"
kind: technique
attached_to:
  - {to: run-the-change-to-verify, as: technique}
---
For each pair of output groups, have the model write inputs where one implementation may fail and the other succeed, run both, and let it judge the actual outputs. The pairwise stage grows with the square of the group count.

## Sources
- notes/items/arxiv-org-abs-2502-14382.md: Algorithm 1, find_maximum_score_tool_assisted_bt
- sources/repos/NovaSky-AI__SkyThought.md: the judge prompt asks for inputs where one implementation may fail and the other succeed, and sees both outputs

## History
- 2026-11-16 b55: created, from the S* paper note
- 2026-11-16 f-b55: moved to run-the-change-to-verify (verifier b55, log 8409): judge-on-executed-outputs duplicated it and is dropped
- 2026-11-17 b100: Sources line from the SkyThought repo study
