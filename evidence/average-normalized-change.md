---
name: Score every round by change normalized toward the target
kind: technique
attached_to:
  - {to: count-feedback-rounds, as: technique}
---
Score each round's passing-test count against the start: gains divided by the gap to the reference count, losses by the starting pass count; average over all rounds, padding a run that ends early with its last value.

## Sources
- sources/repos/SKYLENAGE-AI__SWE-CI.md: summarize.py average normalized change; whether it ranks agents better than the final count is unmeasured

## History
- 2026-11-17 b104: created from the SWE-CI repo study
