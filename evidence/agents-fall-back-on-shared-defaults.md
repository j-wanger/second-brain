---
name: "Without precedent, coding agents fall back on shared defaults"
kind: finding
attached_to:
  - {to: build-on-what-the-workspace-holds, as: evidence+}
---
Where the code holds no precedent to copy, coding agents fall back on their own implementation defaults, and agents from different providers share the same ones.

## Sources
- notes/items/arxiv-org-abs-2610-38244.md: with every existing endpoint removed, four agents from two providers chose the same defaults; the authors argue a repo should record the rationale behind a choice that departs from them

## History
- 2026-11-18 c: demoted from idea agents-fall-back-on-shared-defaults: An observation ('agents fall back on their own implementation defaults', shared across providers), not a rule; it supports 'tell it to build on' what the workspace holds, since without precedent the agent defaults.
