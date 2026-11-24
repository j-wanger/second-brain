---
name: "Reflection memory led on one trap class and trailed on the rest"
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
On 13 clean-start memory traps (39 cells), a reflection baseline passed 22/39 = 0.564 against 15/39 = 0.385 for verbatim memory, but on the other traps it fell to 45/141 = 0.319, below verbatim's 74/141 = 0.525.

## Sources
- sources/repos/iroiro147__dreambench-swe.md: subset analysis, 13 traps x 3 seeds, no test reported; no memory also reached 9/39 = 0.231 on the clean-start subset

## History
- 2026-11-23 b177: created from DreamBench-SWE note item 11 (measurement lens)
