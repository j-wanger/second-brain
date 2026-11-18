---
name: Halt a run when either calibrated outcome head is confident
kind: technique
attached_to:
  - {to: early-stop-pays-above-break-even, as: technique}
---
Train one calibrated classifier for will-succeed and one for will-fail on labelled trajectory prefixes; halt at the first step either passes its threshold (default 0.95), after a minimum step count and a streak of consecutive hits.

## Sources
- notes/items/arxiv-org-abs-2609-02783.md: EarlyEval, two LightGBM heads, Platt-calibrated on a task-split fold; decide_dual in earlyeval/policies/safe_stop.py, with a margin tie-break when both fire
- sources/repos/inphotoo__earlyeval.md: safe_stop.py and policy_presets.yaml (thresholds 0.95 and 0.95, min_step 0, consecutive 1); the streak avoids stopping on one probability spike

## History
- 2026-11-17 b77: created from EarlyEval
- 2026-11-17 b132: Sources line added from the EarlyEval repository note
