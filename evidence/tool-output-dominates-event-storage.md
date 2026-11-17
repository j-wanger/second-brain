---
name: Tool outputs were half the events but most of the stored bytes
kind: finding
attached_to:
  - {to: bound-durable-records, as: evidence+}
---
Across 433 SWE-Bench Verified agent conversations (39,870 events), tool observations were 47.8% of events but 78.0% of storage; replaying a full event log took about 5 ms at the median 82 events.

## Sources
- sources/repos/OpenHands__software-agent-sdk.md: event-sourcing benchmark README; one run, latency re-executed on one local machine

## History
- 2026-11-17 b101: created from the OpenHands software agent SDK
