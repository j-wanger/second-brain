---
name: A full expensive CI set on every pull request caught nothing extra
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
In one project's measured window, running the full Windows set on pull requests caught nothing extra, so it moved to the merge queue, main and nightly; a post-merge-only job rejoins after three green nightlies in a row.

## Sources
- notes/items/gh-reticlehq-reticle.md: docs/gates.md; window size not stated

## History
- 2026-11-16 b47: created from the Reticle study
