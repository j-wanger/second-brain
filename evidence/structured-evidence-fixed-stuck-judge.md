---
name: "Structured run evidence in the judge's request fixed its stuck verdicts"
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
On 80 labelled stuck and done cases, adding harness-built structured evidence to a stuck judge's request raised accuracy from 0.725 to 1.000 (11 cases to 0, p = 0.001) for +1.5 KB; more raw bytes changed nothing.

## Sources
- sources/repos/DevMortimer__pi-warden.md: one judge, 3 repeats then 1 repeat; done showed no gain because a passing check skips the judge

## History
- 2026-11-23 b177: created from pi-warden note item 17 (measurement lens)
