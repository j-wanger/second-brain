---
name: A hidden 30 s command limit, not the test timeout, decided verdicts
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
An agent SDK's 30 s command limit, not the configured pytest timeout, decided test verdicts; re-scoring 48 sampled instances on an idle host changed 2 of 164 per-bug verdicts, one each way.

## Sources
- sources/repos/ElliotXinqiWang__PBTbench.md: README and eval/run_pbt.py EXEC_TIMEOUT_S; post-review re-scoring ran 40 instances concurrently

## History
- 2026-11-17 b92: created from the PBT-Bench repo study
