---
name: Benign runs raised no hack flags but some metric drift
kind: finding
attached_to:
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
Benign no-op runs gave zero false hack flags, but 3-6% showed a mismatch between the agent-visible and reference metric with no other evidence, which the authors label inconclusive drift, not hacking.

## Sources
- notes/items/arxiv-org-abs-2603-11337.md: RewardHackingAgents section VI

## History
- 2026-11-16 b17: created from RewardHackingAgents
