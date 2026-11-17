---
name: Hand the patcher each location with its intended behavior
kind: technique
attached_to:
  - {to: give-the-located-target, as: technique}
---
Have the retrieval agent state, for each code snippet it sees, what the code is meant to do given the issue, and pass bug locations to the patcher as pairs of code and intended behavior.

## Sources
- notes/items/arxiv-org-abs-2408-02232.md: Section III-B, agent_search.py; no ablation removes the statements alone

## History
- 2026-11-16 b49: created from SpecRover
