---
name: Claim a task by compare-and-swap with a heartbeat lease
kind: technique
attached_to:
  - {to: single-writer-agents, as: technique}
---
An agent claims a task with a compare-and-swap on the task's row version, idempotent for the same agent so retries succeed; a heartbeat renews a lease, and a worker that stops heartbeating lets the task revert to ready.

## Sources
- sources/repos/gastownhall__beads.md: internal/storage/issueops/claim.go and lease.go; 5-minute lease, bd reclaim reverts a stale claim (unmeasured)

## History
- 2026-11-17 f-b127: created (verifier b127, log 17645): moved off fenced-lease-writes, whose statement (every write checks the lease) beads does not show
