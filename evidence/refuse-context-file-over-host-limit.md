---
name: Refuse to deploy a context file longer than the host reads
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Before deploying learned context into a host, compare its size with the host's read limit and refuse a file that is longer, instead of letting the host cut it without a word.

## Sources
- sources/repos/Infini-AI-Lab__hermit.md: the Codex deployment refuses an AGENTS.md over project_doc_max_bytes (32 KiB unless set); a deploy flag sets the limit

## History
- 2026-11-17 b96: created from the Hermit repo's Codex host
