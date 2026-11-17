---
name: The cheaper model was slower in wall time, with or without the harness
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
The cheaper model took 15m56s against the frontier model's 6m51s without a harness, and 35m against 19m53s with it, so its lower dollar cost bought no wall time.

## Sources
- notes/items/martinfowler-com-articles-are-harnesses-worth-the-cost-html.md: results table, 10 runs per arm, low reasoning effort, one task

## History
- 2026-11-16 b54: created from Are Harnesses Worth the Cost?
