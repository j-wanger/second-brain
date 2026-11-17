---
name: Probe context-bloat recovery by injecting junk into a correct trace
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Keep the first messages of a correct trace, inject a huge useless tool output, and check whether the agent still finishes: a controlled long-context test without long real tasks.

## Sources
- notes/items/arxiv-org-abs-2606-19380.md: first 7 messages kept, then about 700k tokens of CPython injected

## History
- 2026-11-17 b73: created from ClayBuddy
