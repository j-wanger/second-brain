---
name: A one-hop static test baseline out-recalled agents at very low precision
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
A static baseline keeping tests that import a changed class and call a changed symbol reached 73.8 recall on breaking tests, above every agent, but at 2.0 precision, and still missed about a quarter.

## Sources
- notes/items/arxiv-org-abs-2605-06125.md: TEBench one-hop baseline; its code was not found in the repo

## History
- 2026-11-16 b33: created from TEBench
