---
name: Test stop policies by replaying recorded attempts
kind: technique
attached_to:
  - {to: spend-before-the-run, as: technique}
---
Evaluate stop policies offline: at a token landmark, kill a run and swap in another recorded attempt on that task under a shared hard cap; compare learned restart, matched random restart and continuation.

## Sources
- notes/items/arxiv-org-abs-2610-35971.md: section III-F; no new runs needed; cannot model a restart that sees new context

## History
- 2026-11-16 b10: created from the continue-or-restart paper
