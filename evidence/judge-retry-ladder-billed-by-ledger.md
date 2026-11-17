---
name: Never accept a truncated judge answer, and bill from the call ledger
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
When a model judge scores items, never accept a truncated answer, cap requests per item (six), stop the run after a streak of invalid scores, and bill from the per-request ledger, failed and truncated calls included, not from score rows.

## Sources
- sources/repos/TIGER-AI-Lab__StopLoss.md: stoploss/judges/runner.py; truncated Claude answers climb a max_tokens ladder 4000, 8000, 16000; unmeasured

## History
- 2026-11-17 b106: created from the StopLoss repo
