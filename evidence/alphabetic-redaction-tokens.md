---
name: Redact secrets with deterministic alphabetic tokens
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
When releasing agent traces scored by literal matches, replace each secret with one deterministic alphabetic token everywhere it appears, so redaction cannot create spurious matches with numeric atoms such as PR numbers.

## Sources
- sources/repos/cai-jianfeng__compact-bench.md: scripts/prepare_data.py

## History
- 2026-11-17 b117: created from the compact-bench repo
