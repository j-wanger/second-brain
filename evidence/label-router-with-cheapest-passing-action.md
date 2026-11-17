---
name: Label a recovery router with the cheapest action that passed, on failed attempts only
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Train a recovery router on offline rollouts labelled with the cheapest action that passed, and only on failed first attempts, the sole inputs it sees once deployed; cap the problem text and error output it reads.

## Sources
- sources/repos/Qijia-He__agent-budget-control.md: data_generation/scripts/build_sft_router_v1.py; action costs reflect 2, replan 2, escalate 13; problem cut to 6000 characters, stderr to 800 or 400

## History
- 2026-11-17 b102: created from the agent-budget-control repo
