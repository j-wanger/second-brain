---
name: A hook guard died silently on a new input value
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
A policy hook decided deny, then a strict re-parse of its input failed on a new mode value; it exited 1 with empty output, a non-blocking error, so the tool ran. The guard was dead in that mode, unnoticed.

## Sources
- notes/items/gh-eqtylab-cupcake.md: issue #117; one reported case

## History
- 2026-11-16 b36: created from Cupcake
