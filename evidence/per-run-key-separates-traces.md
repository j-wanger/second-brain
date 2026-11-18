---
name: Give each run its own key on a shared model proxy
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Route concurrent runs through one shared model proxy, giving each run's model object a random API key, so traces and cost split by key; on an API-error retry (up to 10), delete that run's partial trace first.

## Sources
- sources/repos/eth-sri__agentbench.md: README and generate.py

## History
- 2026-11-17 b123: created from the agentbench repo study
