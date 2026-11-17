---
name: A test shares its subject's fate in dead-code analysis
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
Do not count test runs as liveness, or every tested library stays alive. Give each test a back-edge to its subject so both form one strongly connected component: the test goes when its subject goes, and stays while it lives.

## Sources
- notes/items/testing-googleblog-com-2023-04-sensenmann-code-deletion-at-scale-html.md: tests matched to libraries by naming, a test-only marker or name edit distance; a test covering two libraries is unsolved without coverage data
- notes/items/yunjeongiya-github-io-posts-035-en.md: dropping tests from the entry points (Knip --production) shows exports only tests import as unused

## History
- 2026-11-16 b40: created from Google's Sensenmann post; a different answer from tests-as-reachability-entries, which keeps every test
- 2026-11-16 b40: Sources line from the dead-code slash-command post
- 2026-11-16 f-b40: Sources line limited to the Knip fact (verifier b40, log 5825): the 30-candidate count is the note's run on a project's repository
