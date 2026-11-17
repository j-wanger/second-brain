---
name: State kept in files cut the turns needed to resume a killed run
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
Resuming a run killed at about half done took 5.0 turns with a state-file skill, 8.3 with a one-paragraph instruction to keep state in notes, and 13.3 with neither; three trials per arm, author-run, unverified.

## Sources
- notes/items/gh-othmanadi-planning-with-files.md: planning-with-files docs/evals.md test 5; the 5.0 included transcript replay, no longer default
- sources/repos/OthmanAdi__planning-with-files.md: later repo study; all 77 runs passed their tests in every arm, so only turns differed; unforced, the gap compressed (7.2 against 6.8 and 8.2); the 5.0 came from a since-replaced recovery not re-run

## History
- 2026-11-16 b62: created, from the planning-with-files repo's own eval
- 2026-11-17 b101: Sources line from the planning-with-files repo study
