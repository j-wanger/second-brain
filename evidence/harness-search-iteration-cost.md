---
name: One harness-search iteration cost hours, dollars and infrastructure timeouts
kind: finding
attached_to:
  - {to: preregister-runs-keep-failures, as: evidence+}
---
One harness-search iteration of 89 tasks with 2 trials each at concurrency 50 took about 4-6 hours and roughly $500; at high concurrency many failures were API-throughput timeouts, not reasoning failures.

## Sources
- sources/repos/THU-Agent__continual-harness-evolution.md: Meta-Harness Terminal-Bench 2 README, Opus 4.6; depends on API tier and key sharing; no count of timeout failures given
- sources/repos/stanford-iris-lab__meta-harness.md: reference_examples/terminal_bench_2/README.md, the original statement; approximate, depends on API tier

## History
- 2026-11-17 b106: created from the continual-harness-evolution repo
- 2026-11-18 b157: Sources line from the Meta-Harness repo study; statement unchanged
