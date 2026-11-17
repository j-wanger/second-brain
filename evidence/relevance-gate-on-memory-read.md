---
name: A model gate on memory reads returns only "not helpful" for unrelated entries
kind: technique
attached_to:
  - {to: reading-is-a-stage, as: technique}
---
The memory read tool takes the task statement from the environment, not the agent, and asks a strict classifier whether the entry could help. For an entry judged clearly unrelated, it returns only "not helpful" instead.

## Sources
- sources/repos/QuantaAlpha__MemGovern.md: exp_read_filtered.py; temperature 0, leans to HELPFUL unless clearly unrelated; unmeasured

## History
- 2026-11-17 b103: created from the MemGovern repo study
