---
name: State kept in files cut the turns needed to resume a killed run
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
Resuming a run killed at about half done took 5.0 turns with a state-file skill, 8.3 with a one-paragraph instruction to keep state in notes, and 13.3 with neither; three trials per arm, author-run, unverified.

## Sources
- notes/items/gh-othmanadi-planning-with-files.md: planning-with-files docs/evals.md test 5; the 5.0 included transcript replay, no longer default

## History
- 2026-11-16 b62: created, from the planning-with-files repo's own eval
