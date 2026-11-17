---
name: Mark compaction, pruning and injection as steps in the run record
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Record each context change as a system step typed compaction, pruning or injection, with a replace, append or truncate boundary, and flag context a resume or compaction carried over, so an audit can rebuild what the agent saw per step.

## Sources
- notes/items/harborframework-com-docs-trajectory-format.md: ATIF's context_management convention and is_copied_context flag; the audit use is the note's inference, untested

## History
- 2026-11-17 b78: created from Harbor's ATIF
