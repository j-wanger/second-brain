---
name: Check for headroom before a powered run
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Before the powered run of a preregistered experiment, run a headroom check; if it finds no room to improve, stop the run and report the null.

## Sources
- notes/items/gh-veriker-admit-only-what-rederives.md: one of the repo's experiments was stopped this way and kept as a null
- sources/repos/veriker__admit-only-what-rederives.md: exp_z4/SYNTHESIS_Z4.md: the frozen spend gate failed on headroom, so the run was not powered and the instrument not patched (unmeasured)

## History
- 2026-11-16 b15: created from veriker admit-only-what-rederives
- 2026-11-16 f-b15: moved from preregister-runs-keep-failures to small-gaps-need-intervals, beside power-before-running (verifier b15: sizing and stopping a comparison before it runs is already covered there; the b15 store_gap was wrong)
- 2026-11-18 b162: Sources line from a second note on the same repo; statement unchanged
