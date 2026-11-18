---
name: Derive history, display and model replay as separate views of one event log
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Keep one append-only event log and derive three separate views from it: what happened, how it should look, and what the model sees next. The replay view drops reasoning, redirect results and unpaired tool calls.

## Sources
- sources/repos/langfuse__langfuse.md: web/src/features/in-app-agent/ARCHITECTURE.md and persistence.ts; confusing two of the views is named as the failure the feature keeps rediscovering (unmeasured)

## History
- 2026-11-18 b138: created from the langfuse repo study; pure-decide-over-event-log rebuilds views from a log but is about a pure decision core, not separate model and display views
