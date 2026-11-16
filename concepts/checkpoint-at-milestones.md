---
name: Checkpoint progress at milestones, read it on resume
aliases: [milestone commit, handoff file, progress summary]
kind: process
io: {input: "work done since the last checkpoint", operation: "at a milestone, write purpose, progress so far and this step's contribution to disk; read it first on resume", output: "durable state that survives compaction, a new session or a different model"}
state: proposed
hubs:
  - {hub: context-window-limits, edge: used_for, part: "continuing work across compaction or a new session", conditions: "long sessions; agent-discretion commits mean some runs never checkpoint", evidence: "GCC SWE-Bench Verified 0.740 to 0.802 (Claude 4 Sonnet); no seeds, more tool calls than baselines", cost: "a prompt section and a small append/read script"}
  - {hub: na-na, edge: applies_to, part: "track B gene: COMMIT template plus a tool returning the latest entry; test absent vs on request", conditions: "na-na tasks are short; overflow may not be the failure seen", evidence: "proposed", cost: "about half a day"}
  - {hub: nana-pi, edge: applies_to, part: "seat HANDOFF plus mandatory read on resume already does this", conditions: null, evidence: "source says nothing new for the seat", cost: null}
relations:
  - {to: memory-pressure-warning, type: overlaps, why: "shared: the agent writes state to disk before losing context; differs: that one is triggered by a context threshold, this one by the agent at milestones"}
  - {to: knowledge-moves-between-layers, type: supports, why: "the checkpoint is the summary layer that links to the full log"}
---
At each milestone the agent writes a short durable entry: why this line of work exists, progress so far, what this step added. On resume it reads that entry first.

## Implementations
- notes/items/arxiv-org-abs-2508-00031.md: GCC COMMIT writes purpose, rolling progress summary and contribution, then a git commit; CONTEXT read is mandatory on resume

## History
- 2026-11-15 b2: created from GCC, partial overlap with memory-pressure-warning
