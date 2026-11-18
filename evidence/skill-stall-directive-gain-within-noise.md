---
name: A skill directive's accepted gain was matched by a no-op's loss
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Traces showed an agent stalling after loading skills, waiting for them to return; a directive saying a skill does not run on its own was accepted at +0.095, but the next candidate, with no changes, measured -0.095.

## Sources
- sources/repos/skillberry-ai__cap-evolve.md: examples/skillsbench/run_full/JOURNAL.md; 7 validation tasks at 3 trials; the equal and opposite no-op delta puts the gain within noise

## History
- 2026-11-18 b156: created from the cap-evolve repo study
