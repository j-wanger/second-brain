---
name: Detect stalls from hashed trace fields and answer with an escalating ladder
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Flag a stall when action and output hashes repeat the previous turn, the same failing output recurs three or more times, or files are reread without writes; answer with escalating injected notices, spaced and capped per attempt.

## Sources
- notes/items/arxiv-org-abs-2608-26218.md: trace_net_facts.py and the response ladder (repeat notice, duplicate guard, intent gate), 3 turns apart, at most 3 episodes; hash comparisons only; its contribution was not ablated
- sources/repos/sydches__yuj.md: repo study of the trace_nets hurdle dictionary; the checker uses no model call

## History
- 2026-11-16 b54: created from Same Model, Different Harness
- 2026-11-18 b158: Sources line from the Yuj repo study; statement unchanged
