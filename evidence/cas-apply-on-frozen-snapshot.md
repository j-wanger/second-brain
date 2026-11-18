---
name: Decide on a frozen snapshot, apply under compare-and-swap, re-run on a lost swap
kind: technique
attached_to:
  - {to: concurrent-agents-conflict-through-reads, as: technique}
---
Decide an agent run's next state with a pure function over a frozen snapshot; the executor applies one typed action under compare-and-swap, and a failed swap re-enqueues a fresh pass rather than retrying with stale data.

## Sources
- sources/repos/jonwiggins__optio.md: docs/reconciliation.md and reconcile-persistent-agent.ts (unmeasured)

## History
- 2026-11-17 b134: created from the Optio repo study
