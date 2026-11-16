---
name: Derived knowledge must be checkable against its origin
aliases: [raw record stays the source of truth]
kind: principle
parent: null
hubs:
  - {hub: agent-memory, edge: used_for, part: "memory error correction", conditions: null, evidence: article, cost: null}
relations: []
---
Anything derived, such as a note, summary or view, points back to its origin and never replaces it, so it can be checked and corrected later, not only when written.

## Implementations
- Article: a wrong note was fixed against the transcript
- child: raw-value-summary-key (in retrieval, summaries are keys to the raw text)
- child: note-what-the-record-lacks (with a full record, rebuild views and note only its gaps)

## History
- 2026-11-15 seed: created from the worked example in FRAMEWORK.md section 8
- 2026-11-15 s1: added "and never replaces it" so raw-value-summary-key and note-what-the-record-lacks become children (their overlaps both named the raw record as the source of truth); project content moved to consumption layer
