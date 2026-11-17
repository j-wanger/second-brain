---
name: Reverts per change fell while agent-written changes doubled
status: dropped
kind: finding
attached_to:
  - {to: review-only-the-anomalies, as: evidence+}
---
With agents writing about 90% of one product's code and merged pull requests more than doubled, reverts per pull request fell by more than 40% over the same period.

## Sources
- notes/items/claude-dev-blog-solving-code-review-at-anthropic.md: internal metric, baseline and mix not given; not attributed to any one review mechanism

## History
- 2026-11-16 b43: created from the Claude Code team's code review post
- 2026-11-16 f-b43: dropped (verifier b43, log 6297): the drop is tied to no mechanism and the system routes by risk classifiers, so it does not support review-only-the-anomalies; kept as context only
