---
name: Inject results arriving mid-generation as interrupts, but queue them while a function call is being written
kind: technique
attached_to:
  - {to: busy-agent-input-steered-or-queued, as: technique}
---
Notify a generating model of function results that arrive asynchronously by inserting an interrupt block at the end of its token stream; disable interrupts while a function call block is being generated, and queue any arriving then until it closes.

## Sources
- sources/web/arxiv-2412-07017.md: AsyncLM (Gim, Lee and Zhong); the input is function results, not user messages; its accuracy comparison of synchronous and asynchronous calling is not stored here

## History
- 2026-11-24 b183: created; a concrete safe-point rule for input reaching a busy agent: steer at the end of the stream, queue inside a critical section
