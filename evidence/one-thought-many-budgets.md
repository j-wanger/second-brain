---
name: Score several thinking budgets from one thought
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
To compare thinking budgets, sample one thought per question up to the largest budget, then cut it at each smaller budget, close it and read the answer, since an autoregressive model's first tokens do not depend on the cap.

## Sources
- sources/repos/TianyuCodings__S1-Arena.md: thinking_lm.py decide_budgets and run_think_budgets.py; unmeasured

## History
- 2026-11-17 b106: created from the S1-Arena repo study
