---
name: A default-approve plan critic that flags only fixable defects
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Give a plan critic a default-APPROVED stance: it flags only a concrete defect a different plan would fix, and allows at most two revisions.

## Sources
- notes/items/arxiv-org-abs-2606-20629.md: AgentCARD Appendix C.3 prompt, axes completeness, executability and step dependencies

## History
- 2026-11-17 b84: created from AgentCARD
