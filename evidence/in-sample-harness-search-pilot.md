---
name: A small harness-search pilot gained on the tasks it searched
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
With one small model fixed, harness search moved the best score from 0.0 to 0.5 on 4 terminal tasks, 0.0 to 0.7 on 10 code-fix tasks and 0.0 to at least 0.75 on 4 tasks, all in-sample.

## Sources
- sources/repos/THU-Agent__continual-harness-evolution.md: Harbor Meta-Harness probe runs with gpt-5.4-nano; exploratory, no held-out set, no repeat counts
- sources/repos/stanford-iris-lab__meta-harness.md: experimental/harbor_meta_harness/README.md, the original table; eval budget 8, best observed, scored on the tasks used during optimization

## History
- 2026-11-17 b106: created from the continual-harness-evolution repo
- 2026-11-18 b157: Sources line from the Meta-Harness repo study; statement unchanged
