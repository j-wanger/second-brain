---
name: Rebuild one conversation from per-call logs by prefix
kind: technique
attached_to:
  - {to: score-process-from-the-log, as: technique}
---
To rebuild one conversation from logged model calls, normalize each call's history (drop cache markers, signatures, thinking), drop every call whose history is a prefix of a later call, then restore thinking blocks from the logged responses.

## Sources
- sources/repos/MiniMax-AI__mini-vela.md: convert/dedup.py (unmeasured)

## History
- 2026-11-17 b99: created from the mini-vela repo study
