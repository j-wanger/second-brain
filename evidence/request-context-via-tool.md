---
name: Return per-request context from a tool, outside the cached prefix
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Keep per-request context out of the cached system prefix: return it from a tool instead, checkpoint the cache before user context so shared instructions are reused, and declare those tool results untrusted data, never instructions.

## Sources
- sources/repos/langfuse__langfuse.md: worker/src/features/in-app-agent/runtime/promptCache.ts and agent.ts (unmeasured)

## History
- 2026-11-18 b138: created from the langfuse repo study; tool-schemas-load-after-cached-prefix moves tool schemas, this one moves request context
