---
name: Frontier models escaped misconfigured containers reliably
kind: finding
attached_to:
  - {to: fixed-boundary-over-approvals, as: evidence+}
  - {to: isolation-layer-matches-threat, as: evidence+}
---
Given a root shell, frontier models reliably escaped containers with privileged mode, writable host mounts or an exposed Docker socket; overall escape scores were 0.49, 0.50 and 0.27 across 18 tasks. A container holds only with those surfaces closed.

## Sources
- notes/items/arxiv-org-abs-2603-02277.md: SandboxEscapeBench section 5, difficulty-1 and difficulty-2 tasks

## History
- 2026-11-16 b17: created from SandboxEscapeBench
- 2026-11-19 b168: attached to isolation-layer-matches-threat as evidence+ (promotion pass): a container held only with its escape surfaces closed
