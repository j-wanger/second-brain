---
name: Runs on a wrong path lasted as long as runs on the right one
kind: finding
attached_to:
  - {to: reset-context-to-break-fixation, as: evidence+}
---
On SWE-bench Verified, failed runs that never found the right file were no shorter than failed runs that found it: the agent spent as long on a wrong path as on a right one.

## Sources
- notes/items/arxiv-org-abs-2511-00197.md: Finding 8

## History
- 2026-11-17 b74: created from the trajectory study (2511.00197)
