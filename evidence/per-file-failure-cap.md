---
name: "Cap one file's failures in a structure score"
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
In a structure score, cap one file's failures at 1.0, 1.5 or 2.0 by concentration so one bad file cannot sink a dimension, and dampen the weight of dimensions with under 200 checks.

## Sources
- notes/items/gh-peteromallet-desloppify.md: engine/_scoring/detection.py and policy/core.py; not run

## History
- 2026-11-16 b69: created from Desloppify
