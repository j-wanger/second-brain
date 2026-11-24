---
name: In a sandboxed fault-injection testbed, four agents recovered unreliably and partial-data faults drove confident fabrication
kind: finding
attached_to:
  - {to: plant-a-fault-to-run-the-recovery-path, as: evidence+}
---
Over 2,100 faulted runs (four agents, 9 fault types, 30 tasks), recovery was 19-68% correct and 6-26% of runs ended in confident fabrication; faults returning partial data drove fabrication (up to 38%), hard denials drove honest failure.

## Sources
- sources/web/arxiv-2611-28341.md: sandboxed testbed with mocked HTTP and a constrained shell; agents Llama-3.1-8B/70B, DeepSeek-V4 and Claude Haiku 4.5; the authors find the failure mode governed more by fault type than by model, and name the mechanism silent ingestion (faulted data accepted as valid on first contact)

## History
- 2026-11-24 b184: created; evidence+ on plant-a-fault-to-run-the-recovery-path: planted faults the agent does not notice (partial data) exercised a failure that loud faults (denials) did not
