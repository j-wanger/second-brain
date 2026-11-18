---
name: Fail a memory test item if one planted event holds its answer
kind: technique
attached_to:
  - {to: close-easier-paths-to-the-goal, as: technique}
---
For a memory test item meant to need more than recall, check every planted memory event and fail the item if any single event contains the decisive answer literal, so verbatim recall alone cannot pass it.

## Sources
- sources/repos/iroiro147__dreambench-swe.md: scripts/check_synth_no_single_event.py and the v2 preregistration (unmeasured)

## History
- 2026-11-17 b133: created from the DreamBench-SWE repo study
