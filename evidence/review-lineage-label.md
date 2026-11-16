---
name: Label each review's independence from the author's lineage
aliases: [author engine trailer, stripped-clone review]
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
The reviewer reads a fresh clone with the builder's agent instruction files removed at any depth; a commit trailer names each commit's author engine, and the review receipt labels independence yes, no or unknown.

## Sources
- notes/items/gh-kensuh-open-agent-harness.md: read, not run; a canary token proves only file access, as the code's LIMIT string says

## History
- 2026-11-16 b9: created from open-agent-harness
