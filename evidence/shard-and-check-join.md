---
name: Shard a long document word for word and check the shards join back
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Split a document agents work from that is past about 50 KB word for word into named shards with a map file, and have a script report the first source line the shards no longer reproduce when joined.

## Sources
- sources/repos/bmad-code-org__BMAD-METHOD.md: BMAD-METHOD bmad-shard-pro shard_tool.py and the long-documents guide; unmeasured

## History
- 2026-11-17 b117: created from the BMAD-METHOD repo study
