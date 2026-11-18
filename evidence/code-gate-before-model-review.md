---
name: Send back by fixed message unless a test actually failed
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Gate a model reviewer with code: if no test ran, or all passed, a fixed message sends the agent back to regenerate with no model call; only a failing test reaches the model reviewer.

## Sources
- notes/items/arxiv-org-abs-2607-09123.md: ReProAgent execution_review_agent.py; the model reviewer's own value was never isolated

## History
- 2026-11-16 b56: created from ReProAgent
- 2026-11-17 b131: Sources line from the ReProAgent repo study
- 2026-11-18 f-b131: iSEngLab__ReProAgent line removed (verifier b131, log 18199): the paper note was read from the same repository's reviewer code, so one design is now cited twice
