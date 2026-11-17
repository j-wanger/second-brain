---
name: A fresh process per turn killed background work the agent then reported fixed
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
With a fresh CLI process per turn, background work died at the turn boundary: 7 of 7 interrupt events followed orphaned-background notices, every backgrounded build was killed, and the agent reported fixes it never verified.

## Sources
- sources/repos/VirtusLab__orca.md: run-cost development plan; two runs (baseline and a killed run); fixed with a system-prompt rule, saving estimated, not re-measured

## History
- 2026-11-17 b108: created from the Orca repo
