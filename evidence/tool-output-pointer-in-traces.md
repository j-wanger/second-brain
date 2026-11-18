---
name: Traces point to tool output instead of repeating it
kind: technique
attached_to:
  - {to: bound-durable-records, as: technique}
---
In recorded traces, replace tool messages in each generation's input with a pointer to the separate tool observation holding the full output; change only the telemetry, never the prompt sent to the provider.

## Sources
- sources/repos/langfuse__langfuse.md: worker/src/features/in-app-agent/runtime/instrumentation.ts (unmeasured)

## History
- 2026-11-18 b138: created from the langfuse repo study
