---
name: Tag every memory write with its source and gate on it
aliases: [source provenance, trusted-source writes, source-aware retrieval]
kind: pattern
parent: null
hubs:
  - {hub: agent-security, edge: used_for, part: "stopping untrusted input from becoming trusted memory", conditions: "content classifiers miss entries that read like normal facts, so trust follows the source, not the wording", evidence: "MPBench: PromptArmor caught 84% of command-like attacks but 43% of normal-looking ones; other filters flagged 45-53% of benign text; mitigations proposed, not tested", cost: "a source field per entry and a check at write and read"}
  - {hub: agent-memory, edge: used_for, part: "which writes to accept and how to rank entries by trust", conditions: null, evidence: "same", cost: null}
relations:
  - {to: agent-writable-state-is-attack-surface, type: supports, why: "closes write paths from untrusted sources"}
  - {to: deterministic-memory-validator, type: overlaps, why: "shared: a code check at the write boundary; differs: this checks where the content came from, and demotes untrusted entries at retrieval too"}
  - {to: derived-knowledge-checkable-against-origin, type: supports, why: "the source field is the pointer back to the origin"}
---
Record where each memory entry came from. Accept writes only from trusted sources (the owner, graded outcomes), keep untrusted text out of compaction summaries, and rank untrusted entries lower at retrieval.

## Implementations
- notes/items/arxiv-org-abs-2606-04329.md: MPBench proposes scoped write policies, provenance on every write, source-aware retrieval and compaction filters that split trusted from untrusted text
- notes/items/arxiv-org-abs-2606-30306.md: AOEP-v0 event log carries a provenance tier and permission epoch per operation; the survey names provenance preservation an invariant

## History
- 2026-11-15 b3: created from MPBench
- 2026-11-15 b3: refined with the always-on agents survey; statement unchanged
