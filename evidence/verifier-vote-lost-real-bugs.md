---
name: A majority vote over verifiers lost many real bugs for little precision
kind: finding
attached_to:
  - {to: union-of-checkers-catches-more, as: evidence+}
---
A majority vote over several verifiers cut a finding pool from 83 true and 294 false to 52 true and 159 false: precision rose two points, and 31 real bugs were lost.

## Sources
- notes/items/kodus-io-en-ai-code-review-recall.md: Kodus's pipeline experiments

## History
- 2026-11-16 b39: created from the Kodus recall post
