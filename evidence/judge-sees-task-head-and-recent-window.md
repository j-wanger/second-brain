---
name: Give a live monitor the task head and a recent window
kind: technique
attached_to:
  - {to: reading-is-a-stage, as: technique}
---
Build a running monitor's input from the task (the first 3,000 characters of the prompt's transcript) plus the latest 40,000 characters; drop thinking, images and the monitor's own notes, but keep other extensions' notes the model sees.

## Sources
- sources/repos/dbreunig__pi-mast-steer.md: the judge input builder (unmeasured)

## History
- 2026-11-17 b121: created from the pi-mast-steer repo study
