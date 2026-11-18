---
name: Inject the newest violation into context after each tool call
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
When a guard logs a violation, a post-tool hook reads only the new bytes of the violation file and injects the latest block, capped at 8000 characters, telling the agent not to retry unchanged and to satisfy the precondition.

## Sources
- sources/repos/eunomia-bpf__ActPlane.md: hook.rs; the text calls it authoritative feedback from the kernel engine and keeps the tail when capping

## History
- 2026-11-17 b124: created from the ActPlane repo study
