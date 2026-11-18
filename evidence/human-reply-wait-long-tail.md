---
name: "Human replies to coding agents had a long tail past cache lifetimes"
kind: finding
attached_to:
  - {to: warm-cache-only-when-it-pays, as: evidence+}
---
Human replies to coding agents had a median of about 86s, but p90 about 15 min and p99 about 11.2h, so many user turns arrive after a short cache window has expired.

## Sources
- sources/repos/uw-syfi__TraceLab.md: artifacts/human_in_the_loop/human_input_wait; released trace only

## History
- 2026-11-18 b162: created from the TraceLab repo study; the return-before-expiry chance depends on this distribution
