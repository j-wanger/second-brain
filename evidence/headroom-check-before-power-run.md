---
name: Check for headroom before a powered run
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Before the powered run of a preregistered experiment, run a headroom check; if it finds no room to improve, stop the run and report the null.

## Sources
- notes/items/gh-veriker-admit-only-what-rederives.md: one of the repo's experiments was stopped this way and kept as a null

## History
- 2026-11-16 b15: created from veriker admit-only-what-rederives
- 2026-11-16 f-b15: moved from preregister-runs-keep-failures to small-gaps-need-intervals, beside power-before-running (verifier b15: sizing and stopping a comparison before it runs is already covered there; the b15 store_gap was wrong)
- 2026-11-18 b162: Sources line from a second note on the same repo; statement unchanged
- 2026-11-18 f-b162: verifier b162 (log 21497): sources/repos/veriker__admit-only-what-rederives.md line removed: notes/items/gh-veriker-admit-only-what-rederives.md already sources the stopped Z4 run; a second study of one repository, or a paper and its own repo, is not a second source; statement unchanged
