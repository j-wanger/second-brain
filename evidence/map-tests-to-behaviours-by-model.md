---
name: Map each test to the documented behaviours it validates
kind: technique
attached_to:
  - {to: behaviour-coverage-against-intent, as: technique}
---
A model extracts one-sentence expected behaviours from each method's docs and code; then, per test, given the test, method, docs, behaviour list and call-graph nodes, it returns the behaviours that test validates. Untested behaviours are the set difference.

## Sources
- notes/items/arxiv-org-abs-2606-10417.md: bFinder; 3 to 4 minutes and 6K to 8K tokens per method on one A100; dynamic call-graph instrumentation roughly doubles test time

## History
- 2026-11-16 b56: created from Beyond Coverage and Kill Scores
