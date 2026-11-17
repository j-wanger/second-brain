---
name: Cache a worker result only when every input is attested
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Key a cached parallel-worker result by a hash of backend, item, prompt, attested context, write flag and model; when the context, worker identity or workspace cannot be verified, do not cache.

## Sources
- sources/repos/MicTx__spec-harness.md: slots/workflow-runner/scripts/workflow_fanout.py (unmeasured)

## History
- 2026-11-17 b99: created from the spec-harness repo study
