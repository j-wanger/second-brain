---
name: A browser testing tool raised cost with no reliability gain
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
Adding a browser testing tool raised cost by 42-68% with no gain in function or first-try reliability; the extra cost was context re-reading, with cache-read tokens rising from 2.3M to 5.3-7.0M.

## Sources
- notes/items/arxiv-org-abs-2607-02436.md: reasoning-effort study, Playwright cells of 6, one task

## History
- 2026-11-16 b51: created from the reasoning-effort study
