---
name: Tell infrastructure failures from flakes by the shape of failures across runs
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Lay out tests as rows and CI runs as columns: scattered failures mean flakiness, a solid failed column means infrastructure trouble. Log such a run once as infrastructure, not as a failure of each test.

## Sources
- notes/items/engineering-atspotify-com-2019-11-test-flakiness-methods-for-identifying-and-dea.md: Spotify's Odeneye grid; the log-once rule and its many-files threshold are the note's inference

## History
- 2026-11-16 b35: created from Spotify's flaky-test post
