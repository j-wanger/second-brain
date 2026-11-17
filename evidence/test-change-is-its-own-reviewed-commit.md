---
name: A failing test is right until shown wrong; test changes get their own review
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Tell the working agent that a failing test is correct until proven otherwise, and require any test change to be its own separately reviewed commit, so the maker cannot quietly adjust its checker.

## Sources
- notes/items/cockroachlabs-com-blog-experiment-running-hospital-code.md: rule in the pipeline's skill files; unmeasured

## History
- 2026-11-16 b52: created from the Cockroach Labs agent pipeline post
