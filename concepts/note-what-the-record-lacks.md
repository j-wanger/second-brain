---
name: Note only what the primary record cannot show
aliases: [decision notes, derive views from git]
kind: principle
state: proposed
hubs:
  - {hub: agent-memory, edge: used_for, part: "what a memory entry should add on top of an existing log", conditions: "a complete primary record exists (git history, step log)", evidence: "GCC v2 skill design; not measured", cost: "low"}
  - {hub: na-na, edge: applies_to, part: "track B gene: short list of decision notes (rejected alternatives) on request", conditions: null, evidence: "proposed", cost: "cheap"}
relations:
  - {to: raw-value-summary-key, type: overlaps, why: "shared: the raw record stays the source of truth; differs: that one uses summaries as lookup keys, this one limits notes to what the record cannot show"}
  - {to: derived-knowledge-checkable-against-origin, type: supports, why: "views rebuilt from the record cannot drift from it"}
---
When a full record already exists, such as git history, rebuild views from it and write notes only for what it cannot show, such as rejected alternatives.

## Implementations
- notes/items/arxiv-org-abs-2508-00031.md: GCC v2 skill rebuilds context from git show and stores only an intent line and an optional decision note per commit

## History
- 2026-11-15 b2: created from GCC's v2 skill, partial overlap with raw-value-summary-key
