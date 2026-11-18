---
name: "A grader-testing tool still found holes in its own grading dependency"
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Run against its own grading dependency, a grader mutation tool scored 91.3% (42 caught of 46 applied, 223 not applicable) and found 4 holes, 2 blind and 2 coverage gaps; a dated paper snapshot gave 91.4%.

## Sources
- sources/repos/egnaro9__evalmut.md: README and paper; the number moved with the tool; the surviving holes trace to the author's own corpus

## History
- 2026-11-17 b122: created from the evalmut repo note
