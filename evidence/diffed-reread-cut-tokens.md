---
name: A diffed re-read cost a fraction of a full re-snapshot
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
After a one-row change on a 150-row table, a diffed re-read cost 65 tokens against 4,246 for a full re-snapshot, and 17 tokens when nothing had changed.

## Sources
- sources/repos/reticlehq__reticle.md: docs/token-efficiency.md; one dashboard in a regression test, characters/4 proxy, dated readings

## History
- 2026-11-18 b152: created from the Reticle repo study
