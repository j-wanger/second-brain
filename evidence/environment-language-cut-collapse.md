---
name: Translating tool descriptions cut trajectory collapse in one benchmark
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
In one retail benchmark, collapse (5 or more consecutive replies of at most 2 tokens, no tool call) fell from 9.81% in English to 0.65% with only tool descriptions in Chinese and 1.76% with everything in Chinese, 1080 runs each.

## Sources
- sources/repos/JunjieChen0__SimGlot.md: e1_full_analysis.txt; 30 tasks, 6 simulators, 2 user languages, 3 repeats; arms ran in different periods on an unversioned provider model; policy-only 2.59%, error-strings-only 4.54%; component ordering is an observation (17% power)

## History
- 2026-11-17 b96: created from the SimGlot repo
