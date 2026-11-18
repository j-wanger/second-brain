---
name: Pick the failing step in one call, its category in a second
kind: technique
attached_to:
  - {to: label-first-unrecoverable-step, as: technique}
---
Tell the failure judge that violations may be false positives or unrelated to the root cause; optionally judge in two calls, one choosing the failure step index and a second classifying the category given that index.

## Sources
- sources/repos/microsoft__agentrx.md: agentrx/judge/judge.py, up to 3 parse retries per call (unmeasured)

## History
- 2026-11-18 b141: created from the AgentRx repo study
