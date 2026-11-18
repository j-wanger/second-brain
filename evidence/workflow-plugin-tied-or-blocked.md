---
name: A rule-heavy workflow plugin tied the baseline or blocked first use
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
In its author's A/B, a workflow plugin tied the baseline on constructed tasks (8/8, 16/16); on 6 real repositories at first use it solved 0/12 against 12/12 because it waited for setup, and after setup both scored 12/12.

## Sources
- notes/items/gh-jisuzzzz-haechi.md: docs/evaluation-results.md; the author's own small runs, no general advantage claimed, higher time and token use
- sources/repos/jisuzzzz__haechi.md: repo study, docs/evaluation-results.md; results are for one frozen historical package, one model at medium effort, two repetitions per issue

## History
- 2026-11-16 b45: created from the haechi study
- 2026-11-17 b134: Sources line from the haechi repo study; statement unchanged
