---
name: Put the generator's version in its name and recompute on change
kind: technique
attached_to:
  - {to: propagate-invalidation, as: technique}
---
Name each algorithm that derives stored data with its version, such as reason-v6; when any version changes, recompute the stored results that depended on it, so stale derived data cannot pass as current.

## Sources
- notes/items/gh-luci-luci-go-blob-main-analysis-readme-md.md: algorithms/cluster.go sums the versions; any change re-clusters stored failures

## History
- 2026-11-16 b37: created from LUCI Analysis
