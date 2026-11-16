---
name: One prompt line made agents use an available browser on every task
kind: finding
attached_to:
  - {to: build-on-what-the-workspace-holds, as: evidence+}
---
Told in one prompt line to use the browser, agents used it on 200 of 200 tasks against 2 of 200 without it; the pass rate rose 2.5 points for one model and 12 for another.

## Sources
- notes/items/gh-zlab-princeton-sweeper-bench.md: SWEeper-Bench paper Table 3

## History
- 2026-11-16 b24: created from SWEeper-Bench
