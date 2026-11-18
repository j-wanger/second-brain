---
name: Refuse to deploy a context file longer than the host reads
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Before deploying learned context into a host, compare its size with the host's read limit and refuse a file that is longer, instead of letting the host cut it without a word.

## Sources
- sources/repos/Infini-AI-Lab__hermit.md: the Codex deployment refuses an AGENTS.md over project_doc_max_bytes (32 KiB unless set); a deploy flag sets the limit
- sources/repos/google__elephant-goldfish-model.md: tests/unit/test_skill_load_limits.py fails any skill body over a host's 24,000-byte limit and tells authors to move details into an explicitly read reference
- sources/repos/obra__superpowers.md: tests/skill-size/test-skill-size.sh fails the build when any hand-written skill file reaches 20,000 bytes, where post-compaction re-attachment cuts it; rarely needed content moves to reference files

## History
- 2026-11-17 b96: created from the Hermit repo's Codex host
- 2026-11-17 b129: Sources line from the Elephant-Goldfish repo study; statement unchanged
- 2026-11-18 b145: Sources line from the superpowers repo study; statement unchanged
