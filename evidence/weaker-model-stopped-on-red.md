---
name: An agent choosing its own stop finished on failing tests
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
When a test-first agent decided its own stopping point, a weaker model sometimes finished with its own tests still failing.

## Sources
- notes/items/arxiv-org-abs-2608-16742.md: Qwen3-Coder-30B runs; observed, not counted

## History
- 2026-11-16 b52: created from TDD-Agent
