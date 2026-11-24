---
name: In a pricing replay of agent tool sandboxes, tearing down after each call cut instance cost but snapshot restore raised total cost
kind: finding
attached_to:
  - {to: bound-helper-process-footprint, as: mixed}
---
Agent tool sandboxes sat idle over 80% (CPU) and 50% (memory) of the time; tearing them down after each tool call cut their cost 65%, but repeated snapshot checkpoint/restore raised total customer cost to 4.9× the persistent baseline.

## Sources
- sources/web/arxiv-2607-29069.md: costs are an analytic replay against one cloud's MicroVM pricing with Docker sandboxes, one model on three harnesses and two benchmarks; the authors say short keepalive triggers frequent snapshot restore, so current state management and pricing make aggressive suspension uneconomical

## History
- 2026-11-24 b184: created; mixed on bound-helper-process-footprint: idle resources are common (support), but shutting down after each use cost more once state had to be restored (limit)
