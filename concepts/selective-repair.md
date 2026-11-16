---
name: A memory repair must remove the bad and keep the good
aliases: [selective repair, benign preservation, collateral deletion]
kind: principle
parent: null
hubs:
  - {hub: agent-memory, edge: used_for, part: "cleaning a store after a bad write", conditions: "needs a fixed list of good entries that must survive", evidence: "MemSecBench: removal passed 86.3% of poisoned cases, preservation 62.5%, both 56.1%; one setting lifted selective repair 46.3% to 87.6% while attack success barely moved", cost: "a must-survive fixture per store"}
  - {hub: agent-security, edge: used_for, part: "recovering from memory poisoning", conditions: null, evidence: "same", cost: null}
  - {hub: agent-evaluation, edge: used_for, part: "scoring a cleanup", conditions: null, evidence: "same", cost: null}
relations:
  - {to: obligations-before-prohibitions, type: overlaps, why: "shared: a one-sided check has a trivial pass; differs: here wiping everything passes the removal check"}
  - {to: propagate-invalidation, type: supports, why: "removal must reach dependents without taking good entries with it"}
---
Score a cleanup on both sides: the bad entry no longer acts as guidance, and every required good entry survives. Wiping the store passes a removal check, and collateral deletion is the common failure.

## Implementations
- notes/items/arxiv-org-abs-2607-27080.md: MemSecBench checkpoints F1 (repaired) and F2 (every required benign memory from the clean state survives); stopping the attack and repairing the store came apart

## History
- 2026-11-15 b3: created from MemSecBench
