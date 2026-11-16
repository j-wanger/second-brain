---
type: feature
name: "Ingest agent"
project: second-brain
status: built
implemented_in: ["PROCESS.md"]
governed_by:
  - {concept: capture-now-organize-later, status: met, how: "Ingest only files items; hub formation is a separate, later pass.", check: "manual"}
  - {concept: persist-state-before-context-loss, status: met, how: "Files and log lines are written after each source, so an interrupted batch leaves a usable store.", check: "./sb lint --batch"}
  - {concept: derive-from-raw-not-prior-summaries, status: gap, how: "Agents read research notes, which are summaries of the papers and repos, never the originals.", check: "none"}
  - {concept: keep-loaded-context-small, status: met, how: "The agent reads INDEX.md up front and only candidate files after that.", check: "./sb measure (INDEX words)"}
  - {concept: abstain-when-unsupported, status: met, how: "The log has store_gap for decisions the store cannot settle.", check: "manual"}
---
One agent per batch reads each source note, sorts what it says into ideas, findings and techniques, and resolves each against the store before writing.

## Gaps
- derive-from-raw-not-prior-summaries: Agents read research notes, which are summaries of the papers and repos, never the originals.

## History
- 2026-11-16 s2: created from the process audit
