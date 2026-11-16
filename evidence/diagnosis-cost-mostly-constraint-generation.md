---
name: Constraint generation made a failure diagnosis cost over three times more
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
Diagnosing one failed trajectory cost $0.05 with a judge alone and $0.18 with generated constraints, 81% of it spent generating constraints, for an accuracy gain that was small on short traces.

## Sources
- notes/items/arxiv-org-abs-2602-02475.md: AgentRx section 4.4

## History
- 2026-11-16 b29: created from AgentRx
