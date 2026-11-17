---
name: Research agents write the reference an uninformed agent will read
kind: technique
attached_to:
  - {to: precompute-before-the-question, as: technique}
---
Before the main agent starts, two explore agents run in parallel, one on the framework's source and one on web research, and distill what they find into skill files that are the main agent's sole reference.

## Sources
- sources/repos/THU-Agent__continual-harness-evolution.md: AHE explore_agent/run.py and source_agent prompt; the evolver is assumed to have no framework knowledge, and the skill must be written before iteration 20; unmeasured

## History
- 2026-11-17 b106: created from the continual-harness-evolution repo
- 2026-11-17 f-b106: moved from unknown-gaps-need-always-loaded-pointers to precompute-before-the-question (verifier b106, log 15136): the designers know the gap and a separate pass distills a reference ahead of time
