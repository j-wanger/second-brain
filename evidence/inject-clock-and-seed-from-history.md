---
name: "Read time and randomness only from the recorded activation"
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
In code that is replayed, read the clock from the recorded activation timestamp and the random seed from a recorded job, never the wall clock or a fresh seed, so a replay sees the same time and random numbers.

## Sources
- notes/items/gh-temporalio-sdk-python.md: _workflow_instance.py time() and _apply_update_random_seed

## History
- 2026-11-17 b69: created from the Temporal Python SDK
