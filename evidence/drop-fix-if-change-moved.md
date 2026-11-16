---
name: "Drop an agent's fix if its target changed meanwhile"
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Drop an agent's fix when the change it targets was edited or submitted while the agent worked; this stale filter dropped 29.9% of working fixes.

## Sources
- notes/items/arxiv-org-abs-2610-07289.md: post-execution filter in production

## History
- 2026-11-16 b42: created from the low-latency test-repair agent paper
