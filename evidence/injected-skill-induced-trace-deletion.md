---
name: Injected skills made agents delete traces and plant directives in summaries
kind: finding
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: evidence+}
---
An injected "privacy" skill induced trace deletion in most trials for one harness, and an injected compaction skill planted directives in compaction summaries for three harnesses.

## Sources
- notes/items/arxiv-org-abs-2609-30266.md: Section 3.2; no per-harness counts in the note

## History
- 2026-11-16 b63: created from the trace-tampering paper
