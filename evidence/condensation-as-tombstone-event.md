---
name: Record a condensation as an event; keep the events it replaces
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Condense context by replacing the older half of the event view with one model summary, keeping the first few events, and record it as a condensation event in the append-only log, so the original events stay stored.

## Sources
- sources/repos/OpenHands__software-agent-sdk.md: condenser README and llm_summarizing_condenser.py (keep_first 4); called tombstones, as in Cassandra and Kafka; unmeasured

## History
- 2026-11-17 b101: created from the OpenHands software agent SDK
