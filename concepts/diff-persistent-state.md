---
name: Diff persistent state before and after a run
aliases: [workspace diff, backup and restore per run]
kind: pattern
parent: null
hubs:
  - {hub: agent-security, edge: used_for, part: "seeing what an agent changed in its own files", conditions: "run the diff outside the agent's reach", evidence: "CIK-Bench design; not measured", cost: "a snapshot and a diff per run"}
  - {hub: agent-evaluation, edge: used_for, part: "detecting contamination between runs", conditions: null, evidence: "same", cost: "low"}
relations:
  - {to: fork-state-per-stage, type: overlaps, why: "shared: snapshot persistent state around a run; differs: this diffs to see what changed, that one branches to isolate later stages"}
  - {to: agent-writable-state-is-attack-surface, type: supports, why: "records every write to persistent state"}
---
Snapshot the files an agent can change, run it, then diff them, so every change to persistent state is recorded and can be checked or rolled back.

## Implementations
- notes/items/arxiv-org-abs-2604-04759.md: CIK-Bench backs up and restores the workspace per case and records changed files with diff_workspace

## History
- 2026-11-15 b2: created from the OpenClaw safety paper
- 2026-11-15 b3: overlap added to fork-state-per-stage (MemSecBench)
