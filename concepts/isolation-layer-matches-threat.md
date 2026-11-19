---
name: Pick the isolation layer by what the code inside might do
aliases: [isolation tier, container versus microVM]
kind: tradeoff
parent: null
theme: agent-boundaries
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: fixed-boundary-over-approvals, type: overlaps, why: "shared: an agent is held by a boundary; differs: that one decides a boundary instead of per-action approval and that it needs filesystem and network limits, this one how strong the boundary is for a given threat"}
---
Pick the isolation layer by what the code might do: a container holds only with its escape surfaces closed, so code an attacker may steer gets its own kernel, such as a microVM or user-space kernel, at some compatibility cost.

## Implementations
- notes/items/arxiv-org-abs-2603-02277.md: models given a root shell escaped containers through privileged mode, writable host mounts or an exposed Docker socket; the benchmark nests each container in a throwaway VM
- sources/repos/google__gvisor.md: agent sandboxes moved from a plain container runtime to a user-space kernel, which cost accuracy and hit a semantics bug until fixed

## History
- 2026-11-19 b168: created by the promotion pass (theme gap: isolation tier choice) from findings and techniques filed under fixed-boundary-over-approvals and others
