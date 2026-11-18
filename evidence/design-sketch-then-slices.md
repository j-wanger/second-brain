---
name: Write a program design, then build a few vertical slices before a check
kind: technique
attached_to:
  - {to: review-checks-correctness-not-need, as: technique}
---
Before code, write a program design (call-stack trees, file-tree diffs, key signatures); the agent then builds one to three end-to-end vertical slices, and a person checks before more code is written.

## Sources
- notes/items/gh-humanlayer-advanced-context-engineering-for-coding-agents.md: wsff.md, Turning the lights back on; unmeasured
- sources/repos/humanlayer__advanced-context-engineering-for-coding-agents.md: second study: wsff.md goes from architecture to the shape of code, then sends a model 1-3 slices at a time; about 40% of tasks still one-shot (unmeasured)

## History
- 2026-11-16 b60: created from the HumanLayer context-engineering essays
- 2026-11-17 b131: Sources line from the advanced-context-engineering repo study
