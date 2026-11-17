---
name: Lazy sandbox start cut tail latency more than the median
kind: finding
attached_to:
  - {to: report-the-tail-beside-the-median, as: evidence+}
---
Starting the sandbox only when needed cut p50 time to first token by about 60% and p95 by over 90%; the median alone would understate the change at the tail.

## Sources
- notes/items/anthropic-com-engineering-managed-agents.md: vendor-reported; no other benchmarks given

## History
- 2026-11-16 b64: created from Anthropic's Managed Agents post
