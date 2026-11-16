---
name: Develop in place, grade a snapshot in isolation
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
The agent signals done by creating a git tag in its persistent workspace; a watcher snapshots the tree and grades it in a separate one-time container, while the agent keeps working in place.

## Sources
- notes/items/arxiv-org-abs-2603-13428.md: SWE-Milestone Sec. 4.1, harness/utils/snapshot.py

## History
- 2026-11-16 b26: created from SWE-Milestone
