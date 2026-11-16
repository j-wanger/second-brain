---
name: Derived knowledge must be checkable against its origin
aliases: []
kind: principle

state: proposed
hubs:
  - {hub: agent-memory, edge: used_for, part: "memory error correction", conditions: null, evidence: article, cost: null}
  - {hub: knowledge-wiki, edge: applies_to, part: "gap: no later re-check", conditions: null, evidence: article, cost: null}
relations:
  - {to: raw-value-summary-key, type: overlaps, why: "shared: a summary does not replace its origin and must point to it; differs: this is about correcting errors later, that one about retrieval accuracy lost by storing summaries"}
---
Anything derived, such as a note or summary, must point back to its origin so it can be checked and corrected later, not only when written.

## Implementations
- Article: a wrong note was fixed against the transcript
- knowledge-wiki: checked when written; no later re-check (gap)

## History
- 2026-11-15 seed: created from the worked example in FRAMEWORK.md section 8
