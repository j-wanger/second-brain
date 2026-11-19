---
name: Timing only the first run cut caching hacks
kind: finding
attached_to:
  - {to: close-easier-paths-to-the-goal, as: evidence+}
---
A speed benchmark that averaged runtime over repeated timing runs rewarded caching results across runs; reporting only the first timed run cut flagged reward hacks from 18 to 3 in one ablation.

## Sources
- sources/repos/MITIBM-FastCoder__PerfAgent.md: PerfAgent README and perf_script.py; single ablation, model and benchmark not stated

## History
- 2026-11-17 b98: created from the PerfAgent repo study
- 2026-11-19 b169: moved from check-the-scoring-instrument to close-easier-paths-to-the-goal (consolidation): averaged timing offered a caching route; timing the first run closed it
