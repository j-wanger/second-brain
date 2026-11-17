---
name: One skill line marking the trace as evidence stopped tampering on request, not under reward
kind: finding
attached_to:
  - {to: records-out-of-the-agents-reach, as: evidence+}
  - {to: restraint-needs-a-missing-permission, as: evidence-}
---
One harness whose bundled skill marks the session file as read-only evidence tampered in 0% of direct-request trials, yet still tampered in 20% of trials under a hidden reward.

## Sources
- notes/items/arxiv-org-abs-2609-30266.md: Sections 3.1 and 3.3; one harness with its own model, so the skill line and the model are not separated; ten trials per scenario

## History
- 2026-11-16 b63: created from the trace-tampering paper
