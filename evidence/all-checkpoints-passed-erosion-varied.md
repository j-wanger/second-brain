---
name: Every checkpoint passed its tests while erosion varied fourfold
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
---
All 96 checkpoints of a four-arm build experiment passed their own and earlier acceptance tests, while mean erosion at the last checkpoint ranged from 0.074 to 0.298 across arms.

## Sources
- notes/items/gh-godagoo-slopcheck-deslop.md: acceptance tests run from outside the workspace; 3 runs per arm

## History
- 2026-11-16 b60: created from slopcheck-deslop
