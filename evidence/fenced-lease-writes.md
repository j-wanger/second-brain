---
name: Fence every write with the claim's lease id
kind: technique
attached_to:
  - {to: single-writer-agents, as: technique}
---
A worker claims an agent with a renewed lease, and every write checks the claim's lock id, so a worker that lost its lease cannot save anything and only one writer acts on the agent at a time.

## Sources
- notes/items/gh-omnara-ai-omnara.md: 90 s lease renewed about every 30 s (internal/executionpolicy/policy.go)
- notes/items/gh-yongjip-mergetrain.md: mergetrain's SQLite queue holds a lease-token runner lock, so a stale runner cannot write results
- sources/repos/gastownhall__beads.md: a task claim is a compare-and-swap on a row version, idempotent for the same agent so retries succeed, with a 5-minute heartbeat lease after which the task reverts to ready (unmeasured)

## History
- 2026-11-16 b37: created from Omnara
- 2026-11-17 b71: Sources line from mergetrain
- 2026-11-17 b127: Sources line from the beads repo study; statement unchanged
