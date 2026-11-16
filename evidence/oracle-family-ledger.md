---
name: "Track each test's oracle family and refuse repeats"
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
Record each generated test's oracle family and refuse one already tried; treat the target code as reachability evidence, not as an oracle.

## Sources
- notes/items/arxiv-org-abs-2610-04921.md: the generator's plan prompt

## History
- 2026-11-16 b42: created from the LLM-dependent harness testing paper
