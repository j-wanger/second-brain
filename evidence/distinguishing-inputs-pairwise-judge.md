---
name: "Write inputs that split two programs, run both, judge the outputs"
kind: technique
attached_to:
  - {to: judge-on-executed-outputs, as: technique}
---
For each pair of output groups, have the model write inputs where one implementation may fail and the other succeed, run both, and let it judge the actual outputs. The pairwise stage grows with the square of the group count.

## Sources
- notes/items/arxiv-org-abs-2502-14382.md: Algorithm 1, find_maximum_score_tool_assisted_bt

## History
- 2026-11-16 b55: created, from the S* paper note
