---
name: Balancing the slowest shard would not shorten a run whose critical path was another job
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
On five main runs of one project, one Windows shard was longest every time, 160 to 407 s over the shortest, but macOS was the longest job in four of five, so balancing Windows shards would not help.

## Sources
- notes/items/gh-oven-sh-bun-blob-main-scripts-runner-node-ts.md: the note author's measurement over the last five main runs

## History
- 2026-11-16 f-b46: created (verifier b46, missed): a measured case of a part's gain offset by the whole run's critical path
