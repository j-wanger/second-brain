---
name: A small model trained to ask a frontier expert beat the frontier alone
kind: finding
attached_to:
  - {to: match-compute-to-difficulty, as: evidence+}
---
A 7B model trained to call a frontier expert at will reached 42.4% on SWE-bench Verified (prior 7B best 17%), about 4 calls per task, expert tokens about 11%; a frontier model alone at similar budget scored 18.2% and 26%.

## Sources
- notes/items/arxiv-org-abs-2602-22124.md: SWE-Protege, Qwen2.5-Coder-7B with Opus 4.1; one rollout per task; on 400 newer held-out tasks 32.0% without expert calls, 40.3% with Sonnet 3.7
- conflicts with: weak-primary-cannot-escalate

## History
- 2026-11-17 b74: created from SWE-Protege
