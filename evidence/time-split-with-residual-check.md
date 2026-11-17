---
name: Split wall time from recorded durations and report the residual
kind: technique
attached_to:
  - {to: judge-part-changes-by-whole-run, as: technique}
---
Split an agent's wall time per turn into model, tool and test time by summing recorded durations, and report the residual, end-to-end minus the parts, to check the fields still cover wall time after a harness upgrade.

## Sources
- notes/items/gh-uw-syfi-tracelab.md: user_turn_decomposition/analyze.py sums generation and tool time per user turn and reports the residual, inferring generation time from timestamps; reading recorded durations, a test-time split and the post-upgrade residual check are the note's proposal; unmeasured

## History
- 2026-11-16 b47: created from the TraceLab repository study
- 2026-11-16 f-b47: Sources line corrected (verifier b47, log 7032): TraceLab infers generation time from timestamps; recorded durations, the test split and the residual check after an upgrade are the note's proposal
