---
name: Showing the function body raised generated tests' pass rate most
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence-}
---
Removing the function body from the test-writing prompt hurt the passing rate most (Cliff's delta 0.582), then the doc comment (0.531, from only 8 packages); measured on passing rate, not on finding bugs.

## Sources
- notes/items/arxiv-org-abs-2302-06527.md: RQ5 ablation; usage snippets were not significantly worse to drop

## History
- 2026-11-16 b54: created from TestPilot
