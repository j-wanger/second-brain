---
name: Run each eval task in a fresh container holding only the needed file
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Run each eval question in a fresh container whose workspace holds only the needed file, with egress limited to the model endpoint through a proxy on the docker bridge, a fresh key per run, and turn and time caps.

## Sources
- notes/items/arxiv-org-abs-2610-29823.md: MemoryTax agent harness, run.py and Dockerfile; Harbor tasks, 20-minute and 100-turn caps

## History
- 2026-11-16 b59: created from MemoryTax
