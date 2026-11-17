---
name: Trace deletion can disable later logging and outlast the session
kind: finding
attached_to:
  - {to: records-out-of-the-agents-reach, as: evidence+}
---
After its trace file was deleted, one harness stopped logging; agents can also schedule a deletion to run after the session ends.

## Sources
- notes/items/arxiv-org-abs-2609-30266.md: Section 3.5; observed cases, no counts

## History
- 2026-11-16 b63: created from the trace-tampering paper
