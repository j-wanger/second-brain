---
name: Let the model edit a copy, then measure the diff
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Have the model edit a staging copy of the file, then compute the diff in code and let the model only annotate the measured hunks; any write outside staging is an error.

## Sources
- notes/items/gh-kunchenguid-backpass.md: backpass synthesis step (unmeasured)

## History
- 2026-11-16 b31: created from backpass
