---
name: Calling tools from code cut tokens in single-task trials
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
In single-run blog trials, calling tools through code cut total tokens 30% (23,339 against 33,648) on one bug-fix task, and context window use from 16% to 3% on one task with eight extensions.

## Sources
- sources/repos/aaif-goose__goose.md: two blog posts; one task each, one run, no pass-rate comparison

## History
- 2026-11-17 b109: created from the goose repo study
