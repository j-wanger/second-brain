---
name: "Pin each dataset by revision and check loads against expected row counts"
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Keep a manifest per dataset with its pinned source revision, check date, license and expected row counts; check a full load against the counts, and keep dataset, revision, file, record key and reader version on each run.

## Sources
- notes/items/gh-yzhao062-agentpile.md: corpora/manifests/*.json

## History
- 2026-11-17 b69: created from agentpile
