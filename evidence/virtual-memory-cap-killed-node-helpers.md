---
name: An address-space cap killed normal Node-based helper sessions in one harness
kind: finding
attached_to:
  - {to: cgroup-scope-per-spawn-tree-under-capped-slice, as: evidence+}
---
Node/V8 helpers reserve virtual memory far above real use (roughly 2 GB for 4 idle worker threads, 3.4 GB for 8; fetch() cannot allocate its Wasm parser under 5 GB), so a 4 GB address-space cap killed normal MCP-heavy sessions.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: resource-protection.md; rough single measurements, Node/V8 and one GraalVM CLI only

## History
- 2026-11-23 b181: created; the measured reason the cgroup technique caps resident, not virtual, memory
- 2026-11-24 f-b181: verifier b181 (log 23291): statement gives the source's reason (reservations far above use, and the 5 GB fetch() figure that exceeds the cap) instead of deriving the 4 GB kill from the 2 and 3.4 GB figures; cgroup clause dropped for length
