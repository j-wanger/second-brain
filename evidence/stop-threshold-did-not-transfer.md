---
name: A calibrated stop threshold killed far more successes on another benchmark
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
A stop threshold calibrated for a 2-10% false-kill target killed 27.8% of successes on SWE-bench Pro, keeping 72.2%, while cutting cost per solve 24.2%.

## Sources
- notes/items/arxiv-org-abs-2610-25525.md: Table 2, GPT-5.6 Luna; offline replay
- sources/repos/TIGER-AI-Lab__StopLoss.md: the homepage pairs it with Verified, 1.0% of successes stopped at similar tier AUC (0.622 against 0.614); longer successful Pro runs (median 16 against 13 steps) offered as one untested contributor

## History
- 2026-11-16 b67: created from StopLoss
- 2026-11-17 f-b67: moved from spend-before-the-run to select-changes-with-the-deployed-agent, beside stop-monitor-failed-across-model-family (verifier b67, log 10514): calibrated on one setting, failed on another; statement unchanged
- 2026-11-17 b106: Sources line from the StopLoss repo; statement unchanged
