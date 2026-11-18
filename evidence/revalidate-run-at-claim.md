---
name: Revalidate a queued run when claimed, with a per-run tool key
kind: technique
attached_to:
  - {to: agent-reads-with-askers-access, as: technique}
---
When a queued agent run is claimed, revalidate everything, trusting nothing from enqueue time; mint a per-run tool key expiring at claim plus the maximum run duration, and rebuild tool grants so role changes take effect.

## Sources
- sources/repos/langfuse__langfuse.md: worker/src/features/in-app-agent/executeInAppAgentRun.ts (unmeasured)

## History
- 2026-11-18 b138: created from the langfuse repo study
