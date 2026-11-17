---
name: Compaction cost more than full history on short tasks once cache hits were priced
kind: finding
attached_to:
  - {to: stable-prefix-for-cache, as: evidence+}
---
On 4 to 7 step tasks, priced at cache-hit rates, summary compaction cost 1.28 to 1.85 times and clear-then-summarize 1.44 to 3.11 times the input cost of keeping full history; summary requests hit the cache only 2% to 10%.

## Sources
- sources/repos/Qin-sor__agent-context-lab.md: README cache experiment, 60 runs on deepseek-flash, 10 runs per cell; full history never reached the context limit, and cost ratios are confounded by step-count differences

## History
- 2026-11-17 b102: created from the agent-context-lab repo note
