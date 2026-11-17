---
name: Prompt a mutant generator once per control-flow chunk, with the whole method shown
kind: technique
attached_to:
  - {to: give-the-located-target, as: technique}
---
Split a method into chunks at its control-flow nodes, each line in exactly one chunk, and call the model once per chunk with the whole method as context but "only mutate these lines", so mutants spread across the code.

## Sources
- notes/items/arxiv-org-abs-2603-24560.md: Sec 3.2 and 3.4, Algorithm 1; about 4.6 calls per method

## History
- 2026-11-16 b67: created from SMART
