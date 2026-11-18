---
name: "Record each side effect; replay deterministic orchestration after a crash"
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Split long-running code into deterministic orchestration and activities: every call touching the world (model, tool, HTTP) runs as an activity whose result goes into an event history; after a crash, re-run the orchestration against that history instead of re-executing activities.

## Sources
- notes/items/gh-temporalio-sdk-python.md: Temporal Python SDK workflow and activity split; replay raises NondeterminismError on a command mismatch; not run
- sources/repos/vercel-labs__durable-harness.md: packages/harness-process/src/tools.ts: with built-in tools off, every tool goes through a bridge keyed by tool-call id, so a re-issued finished call gets its recorded result (unmeasured)

## History
- 2026-11-17 b69: created from the Temporal Python SDK
- 2026-11-18 b162: Sources line from the durable-harness repo study; statement unchanged
