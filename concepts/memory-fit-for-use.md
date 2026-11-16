---
name: When memories disagree, pick the one fit for the query
aliases: [memory conflict types, fitness for use, dynamic / static / conditional conflict]
kind: principle
parent: null
hubs:
  - {hub: agent-memory, edge: used_for, part: "choosing among stored memories that disagree", conditions: null, evidence: "MemConflict: six memory systems, conflict-recognition score 0.07-0.25; static conflicts hardest; one system 0.42 static accuracy with 0.07 recognition (12 synthetic users, no intervals)", cost: "a validity check per conflicting pair"}
relations:
  - {to: abstain-when-unsupported, type: supports, why: "an unresolved conflict is a case to flag rather than answer confidently"}
  - {to: append-only-memory, type: supports, why: "keeping all versions lets a later check choose among them"}
---
A stored memory is valid for a query only if it is current, true and applies to the query's condition. Newest-wins is right only for real updates; a later false claim must not overwrite a fact, and conditional values coexist.

## Implementations
- notes/items/arxiv-org-abs-2605-20926.md: MemConflict plants dynamic (true update), static (false later claim) and conditional (value per condition) conflicts, and scores whether systems notice them
- child: drop-stale-before-exposure (the dynamic case: a true update supersedes the old value)
- notes/items/arxiv-org-abs-2606-30306.md: always-on survey's skill shadowing: a stored procedure that once worked is reused after the goal changed, without re-testing (applicability lost)

## History
- 2026-11-15 b3: created from MemConflict as the general case of drop-stale-before-exposure, which covers only true updates
- 2026-11-15 b3: refined with the always-on agents survey; statement unchanged; the applies-to-the-condition test holds for stored procedures too
