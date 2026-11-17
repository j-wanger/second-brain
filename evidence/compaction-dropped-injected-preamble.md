---
name: Automatic compaction dropped most of an injected preamble
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
In one harness, automatic compaction turned a 103,723-byte injected preamble into a 13,037-byte checkpoint, and the first model call after compaction lacked the full preamble; re-injecting it once per new checkpoint restored it for later calls.

## Sources
- sources/repos/aerovato__operator-memory.md: Antigravity CLI injection guide; one compaction run; quota errors prevented a clean end-to-end success claim, and an earlier attempt was invalid

## History
- 2026-11-17 b110: created from the operator-memory repo study
