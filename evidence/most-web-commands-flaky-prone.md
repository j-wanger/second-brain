---
name: Two thirds of web test commands let the page change after they returned
kind: finding
attached_to:
  - {to: wait-on-the-condition-not-time, as: evidence+}
---
65.7% of 1,743 web end-to-end test commands across 7 projects were flaky-prone: a page mutation landed after the command's promise settled, so the next assertion could read a stale page.

## Sources
- notes/items/arxiv-org-abs-2402-09745.md: WEFix section 4, recorded with an injected MutationObserver

## History
- 2026-11-17 b78: created from WEFix
