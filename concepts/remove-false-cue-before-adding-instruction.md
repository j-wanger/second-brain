---
name: Without a measure, remove a false cue rather than add an instruction
aliases: [unmeasured prompt edits, subtract before you add]
kind: principle
parent: null
theme: context-engineering
hubs:
  - {hub: agent-misuses-its-tools, role: primary}
relations:
  - {to: check-a-setting-by-its-effect, type: borrows_from, why: "takes from it that wording changes behaviour in ways only a behavioural check shows; this one says which edit is the safer bet when no such check exists"}
---
When nothing measures how a wording change in model-facing text alters behaviour, prefer removing a false cue to adding an instruction. Removal cannot induce new behaviour; an added instruction can.

## Implementations
- sources/repos/tintinweb__pi-subagents.md: src/status-note.ts: two instructions tried in a subagent's status note were cut, and the tool the parent is steered away from is never named, since naming it only raises its salience (unmeasured)

## History
- 2026-11-18 b160: created from the pi-subagents repo study
