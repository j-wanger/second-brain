---
name: A profiling harness doubled expert-matching optimization patches over a general one
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
With GPT-5.1 fixed, a harness that profiles, intercepts the agent's stop and re-measures raised expert-matching patches from 19.6% to 41.2% on GSO and from 26% to 74% on SWE-fficiency-Lite over OpenHands; Codex scored 17.7 and 39.

## Sources
- sources/repos/MITIBM-FastCoder__PerfAgent.md: PerfAgent README tables; one model, GSO 102 tasks and a 100-task subset; timing is hardware-sensitive with some run variance; no trial count stated

## History
- 2026-11-17 b98: created from the PerfAgent repo study
