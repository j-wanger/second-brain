---
name: Within a turn, run reads in parallel, then writes one at a time
kind: technique
attached_to:
  - {to: concurrent-agents-conflict-through-reads, as: technique}
---
Within one model turn, run the read tools in a thread pool, then run the write tools one at a time after the reads, in the order the model asked.

## Sources
- sources/repos/anthropics__single-agent-loop-kit.md: reference_loop/loop.py, max 8 read workers (unmeasured); unlike batching only consecutive reads, every read moves ahead of the turn's writes

## History
- 2026-11-17 b114: created from the single-agent-loop-kit repo study
