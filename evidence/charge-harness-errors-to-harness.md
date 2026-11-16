---
name: Charge harness errors to the harness; exclude infra errors with counts
aliases: [separate termination, grade and side-effect fields]
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Record termination, grade and side effects as separate fields. A harness error counts against the harness, while model and infrastructure errors are excluded with their counts published.

## Sources
- notes/items/gh-garrytan-g-harness-evals.md: the program's trial contract, with a frozen manifest and agent and grader in separate containers
- notes/items/arxiv-org-abs-2510-11977.md: the note tags agent-failed versus environment-failed before any change is credited or blamed, since about 40% of failures were environment barriers
- notes/items/arxiv-org-abs-2609-11987.md: each run appends a ledger row with end reason and grade "ungraded" until a separate offline oracle fills it
- notes/items/arxiv-org-abs-2610-04433.md: record why each trial ended (pass, model stop, output cut, overflow, step cap, wall clock, infra) and hold caps equal across arms

## History
- 2026-11-16 b9: created from g-harness-evals
- 2026-11-16 b16: Sources line from the Holistic Agent Leaderboard; statement unchanged
- 2026-11-16 b18: Sources line from Harness or Model?; statement unchanged
- 2026-11-16 b18: Sources line from What Does a Harness Buy?; statement unchanged
