---
name: Variants repaired from the program under test made more precise oracles than fresh solutions
kind: finding
attached_to:
  - {to: repaired-variants-as-differential-oracle, as: evidence+}
---
On TrickyBugs C++ at two variants, repaired variants of the program under test gave oracle precision 0.6991469199396292, against 0.2636987240299441 for solutions written from the problem description alone; the two arms also differed in input source.

## Sources
- sources/repos/RinCloud__TrickCatcher.md: Analysis/RQ1&RQ5.ipynb, k=2 rows; model not stated in the repo; a differential oracle, not a test writer, and confounded by input source

## History
- 2026-11-17 b103: created from the TrickCatcher replication package
- 2026-11-17 f-b103: evidence- link to checker-sees-intent-not-code removed (verifier b103, log 14880): out of that idea's scope and confounded, so no rewording is warranted; kept as evidence+ on repaired-variants-as-differential-oracle
