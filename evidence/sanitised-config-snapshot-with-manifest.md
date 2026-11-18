---
name: Freeze the config under test as a sanitised, hashed snapshot
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Before trials, freeze the agent config under test as a symlink-free copy without server entries, model pins, credential files or blobs over 1 MiB, hash it into a manifest, and scan it for credential-shaped strings.

## Sources
- sources/repos/rbartoli__harnesstax-replication.md: scripts/snapshot-config.sh (unmeasured)

## History
- 2026-11-18 b151: created from the harnesstax-replication repo study
