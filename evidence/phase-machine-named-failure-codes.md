---
name: Hold an agent workflow in a phase machine with named failure codes
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
  - {to: limits-outside-the-agent, as: technique}
---
Enforce the workflow with a phase state machine that emits named failure codes, such as PHASE ORDER VIOLATION; cap auto-fix loops at 3, and reset the cap on a human rejection.

## Sources
- notes/items/arxiv-org-abs-2606-26924.md: Rel(AI)Build section 4.5; described and conformance-tested, not evaluated

## History
- 2026-11-17 b84: created from the Rel(AI)Build control plane paper
