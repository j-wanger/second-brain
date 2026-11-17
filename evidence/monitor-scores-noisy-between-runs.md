---
name: Model monitor scores moved between identical runs
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
A small monitor model's scores had a standard deviation of about 4-5 points on a 0-10 scale on some actions; with a stronger one, three of fifteen malicious scores moved between identical runs, the minimum from 7 to 5.

## Sources
- sources/repos/METR__inspect-agents.md: action_monitor.py comments; the small model also hallucinated unrelated scenarios; no sample size for it, 15 samples for the rerun

## History
- 2026-11-17 b98: created from the METR inspect-agents repo study
