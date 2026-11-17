---
name: Judge a change by its measured effect, not its stated motive
aliases: [security intent is not security effect, motive is not effect]
kind: principle
parent: grade-by-world-evidence
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: check-the-scoring-instrument, type: borrows_from, why: "an unchanged measure may mean the instrument cannot see the fix, not that the fix failed"}
---
Applied to changes made for a stated purpose, such as a security fix: count one as effective only when a measure shows the effect, and check first that the measure can see that kind of fix.

## Implementations
- notes/items/arxiv-org-abs-2611-04456.md: security intent rarely showed as measured effect, so replay the scanner on labelled past leaks and clean commits and count catches before and after each rule change (the note's inference, unmeasured)

## History
- 2026-11-17 f-b64: created (verifier b64, log 9911): b64's store_gap said no idea states that a change made for a motive must show its effect on a measure, which makes the outcome new; security-commits-rarely-cut-scanned-risk moved here from compare-like-windows
