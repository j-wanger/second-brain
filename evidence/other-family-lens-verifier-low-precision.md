---
name: An other-family verifier caught more plants and raised more false alarms with named checks than without
kind: finding
attached_to:
  - {to: scope-model-reviewer-to-narrow-checks, as: mixed}
---
On the same 20 plants, other-family verifier runs caught 17 and 16 with named checks, against 13 and 14 without them in an earlier run; false alarms were 8 and 6 with the checks, against 1 and 2.

## Sources
- sources/runs/exp-verifier-lens-cross-family.md: own run, preregistered; the arm with the checks; one other-family model (gpt-6-astra), two runs on this batch; the other family had grep, not the store's find, so a weaker duplicate check, and a brief with files instead of git; false alarms blind-rechecked
- sources/runs/exp-verifier-cross-family.md: own run, preregistered; the arm without the checks, same model and plants, run a day earlier; its false alarms (lines the production pass judged correct) were not blind-rechecked

## History
- 2026-11-19 b172: created from own run exp-verifier-lens-cross-family
- 2026-11-19 f-b172: verifier b172 (log 22989): renamed and restated to the measured comparison of the two own runs on the same plants (owner's choice); evidence- to mixed (catch rose, false alarms rose); added exp-verifier-cross-family as a source; limits on the Sources lines
