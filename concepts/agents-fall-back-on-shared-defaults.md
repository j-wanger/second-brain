---
name: Without precedent, coding agents fall back on shared defaults
aliases: [agent implementation defaults, convergent defaults]
kind: principle
parent: null
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: build-on-what-the-workspace-holds, type: contrasts, why: "that idea concerns what the workspace holds; this one what agents do when it holds nothing to copy"}
status: dropped
demoted_to: agents-fall-back-on-shared-defaults
---
Where the code holds no precedent to copy, coding agents fall back on their own implementation defaults, and agents from different providers share the same ones.

## Implementations
- notes/items/arxiv-org-abs-2610-38244.md: with every existing endpoint removed, four agents from two providers chose the same defaults; the authors argue a repo should record the rationale behind a choice that departs from them

## History
- 2026-11-16 f-fix-b55: created (verifier fix-b55, log 8972): f-b52 dropped agents-shared-defaults-without-precedent with the store_gap 'no idea covers independent agents sharing the same implementation defaults', which makes the outcome new
- 2026-11-18 c: demoted to finding agents-fall-back-on-shared-defaults on build-on-what-the-workspace-holds: An observation ('agents fall back on their own implementation defaults', shared across providers), not a rule; it supports 'tell it to build on' what the workspace holds, since without precedent the agent defaults.
