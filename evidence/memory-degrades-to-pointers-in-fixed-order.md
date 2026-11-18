---
name: Fit memory to the window by swapping elements to pointers in a fixed order
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Give each memory element a whole form and a short pointer form; when tokens run short, switch elements to pointers in a fixed rung order, oldest first, while core and governing words never degrade.

## Sources
- sources/repos/razzant__ouroboros.md: ouroboros/memory_floor.py (unmeasured)

## History
- 2026-11-18 b151: created from the Ouroboros repo study
