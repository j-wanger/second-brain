---
name: In the authors' tests, a staging filesystem (YoloFS) let agents self-correct in 8 of 11 hidden-side-effect tasks, with fewer user interactions than Claude Code
kind: finding
attached_to:
  - {to: fixed-boundary-over-approvals, as: evidence+}
---
In the authors' evaluation, YoloFS, which stages an agent's file changes until the user commits them, let agents self-correct in 8 of 11 hidden-side-effect tasks and averaged 0.4 user interactions per task against Claude Code's 0.9, passing 99% against 98%.

## Sources
- sources/web/arxiv-2604-13536.md: authors' own system; small task sets; filesystem actions only, so external sends or publishes cannot be staged this way; the comparison is against a different agent product, not the same agent with approvals

## History
- 2026-11-24 b189: created from the YoloFS paper, against fixed-boundary-over-approvals
