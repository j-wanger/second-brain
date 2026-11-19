---
name: Probe context-bloat recovery by injecting junk into a correct trace
kind: technique
attached_to:
  - {to: measure-effective-context-length, as: technique}
---
Keep the first messages of a correct trace, inject a huge useless tool output, and check whether the agent still finishes: a controlled long-context test without long real tasks.

## Sources
- notes/items/arxiv-org-abs-2606-19380.md: first 7 messages kept, then about 700k tokens of CPython injected

## History
- 2026-11-17 b73: created from ClayBuddy
- 2026-11-19 b169: moved from keep-loaded-context-small to measure-effective-context-length (consolidation): injecting a huge useless tool output tests whether the agent still meets the task at a larger assembled context
