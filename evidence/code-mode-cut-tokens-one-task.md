---
name: Calling tools from code cut tokens in single-task trials
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
  - {to: agent-writes-programs-over-tools, as: evidence+}
---
In single-run blog trials, calling tools through code cut total tokens 30% (23,339 against 33,648) on one bug-fix task, and context window use from 16% to 3% on one task with eight extensions.

## Sources
- sources/repos/aaif-goose__goose.md: two blog posts; one task each, one run, no pass-rate comparison

## History
- 2026-11-17 b109: created from the goose repo study
- 2026-11-17 f-b109: also attached as evidence+ to agent-writes-programs-over-tools (verifier b109, log 15563): a measured result about calling tools from code attaches to that technique's idea
