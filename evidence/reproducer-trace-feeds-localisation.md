---
name: The reproducer's stack trace is input to bug localisation
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
Have the reproducer print its traceback through a fixed helper so line numbers are clean, and give that stack trace to the step that localises the bug.

## Sources
- notes/items/gh-autocoderoversg-auto-code-rover.md: app/inference.py _run_one_task; not ablated

## History
- 2026-11-16 b53: created from the AutoCodeRover repo
