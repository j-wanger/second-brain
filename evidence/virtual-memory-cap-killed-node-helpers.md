---
name: An address-space cap killed normal Node-based helper sessions in one harness
kind: finding
attached_to:
  - {to: cgroup-scope-per-spawn-tree-under-capped-slice, as: evidence+}
---
Node/V8 helpers reserved roughly 2 GB virtual memory for 4 idle worker threads and 3.4 GB for 8, so even a 4 GB address-space cap killed normal MCP-heavy sessions; the harness caps resident memory by cgroup instead.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: resource-protection.md; rough single measurements, Node/V8 and one GraalVM CLI only

## History
- 2026-11-23 b181: created; the measured reason the cgroup technique caps resident, not virtual, memory
