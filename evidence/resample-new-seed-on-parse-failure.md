---
name: Resample with a derived seed after a server parse failure
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
When the server cannot parse what the model wrote, resample with a seed derived from the run's seed, up to 4 times, since the same seed would give the same output; then count one failed run.

## Sources
- sources/repos/Chuw1__handoff-audit.md: the repo's runner

## History
- 2026-11-17 b90: created from the handoff-audit repo
