---
name: Agents read a precedent log only people may write
kind: technique
attached_to:
  - {to: write-provenance-gate, as: technique}
---
Keep an append-only log of human decisions as precedent; agents check it before escalating, and only people may add to it.

## Sources
- notes/items/cockroachlabs-com-blog-experiment-running-hospital-code.md: unmeasured

## History
- 2026-11-16 b52: created from the Cockroach Labs agent pipeline post
