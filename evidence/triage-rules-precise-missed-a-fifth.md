---
name: Ordered triage rules were precise, said unknown often and missed a fifth of regressions
kind: finding
attached_to:
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
On one repository's CI history, ordered triage rules labelled 319 of 319 regressions and 2,092 of 2,092 pre-existing failures correctly, found 319 of 406 regressions (78.6%), and left 456 of 3,620 failures (12.6%) unknown.

## Sources
- sources/repos/PramodBasavarajMenasi__siftwise.md: docs/eval-results.md on substrate; labels are proxies partly built from the engine's own links, 8 days of history, one episode holds 332 of the 406 regressions

## History
- 2026-11-17 b102: created from the siftwise repo study
