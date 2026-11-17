---
name: Parallel agents write their own files with conditional writes
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Parallel agents sharing a repository as memory each write their own file; every write carries the file's current hash, so a racing writer is refused and retries with jittered backoff instead of overwriting. The harness, not the agent, publishes.

## Sources
- sources/repos/NVIDIA__OpenShell.md: multi-agent-notepad example over the GitHub contents API (HTTP 409 on a stale SHA); the README says it stops fitting above roughly 10 writes per second; unmeasured

## History
- 2026-11-17 b100: created from the OpenShell repo study
