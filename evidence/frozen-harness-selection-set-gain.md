---
name: A reflected-on frozen harness tripled wins on its own selection set
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
After 5 reflection rounds, a frozen code harness with a cheap runtime judge raised a game-playing win rate from 25% (3/12) to 75% (9/12); the kept harness was the round-3 candidate, and the same 12 games chose it.

## Sources
- sources/repos/TianyuCodings__JevHarness.md: README Pokemon battle result; single run; the authors state it is not an independent estimate on unseen games

## History
- 2026-11-17 b106: created from the JevHarness repo study
- 2026-11-17 f-b106: moved from deterministic-baseline-first to record-harness-version (verifier b106, log 15181): both arms are frozen harnesses with the same judge model, so it shows a harness revision changing the score, not code against model judgment
