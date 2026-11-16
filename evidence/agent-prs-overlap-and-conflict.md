---
name: Concurrent agent pull requests overlapped often and conflicted in one pair in five
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence+}
---
Of 33,596 agent pull requests, 79.4% were open while another in the same repository was; replayed pairs conflicted textually 19.8% of the time for one agent (119/601) and 41.7% across agents (48/115).

## Sources
- notes/items/arxiv-org-abs-2607-04697.md: AIDev-pop corpus, one pair per repo; the replay merges two heads without the base tip, so main drift may count as inter-PR conflict (inferred)

## History
- 2026-11-16 b33: created from the agent pull-request conflict study
