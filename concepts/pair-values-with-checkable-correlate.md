---
name: State a value in guidance with something the agent can check it against
aliases: [independent anchor for a value, checkable correlate]
kind: principle
parent: null
theme: context-engineering
hubs:
  - {hub: stale-or-conflicting-facts, role: primary}
relations:
  - {to: derived-knowledge-checkable-against-origin, type: borrows_from, why: "both make a stated value checkable against something independent of it; that idea links a derived note to its origin, this one pairs a value in guidance with a correlate the agent can check"}
  - {to: tool-output-states-its-limits, type: overlaps, why: "shared: agents repeat what loaded text asserts; differs: that idea is about a tool's returned text stating its limits, this one about values written into guidance"}
---
Agents adopt values written in loaded guidance almost without question, even absurd ones, and rarely flag a conflict. State each decision value with an independently checkable correlate, so a wrong value can be caught.

## Implementations
- sources/repos/intel__dokimi.md: the authors' authoring rule from their planted-value study; only values with an independent anchor resisted

## History
- 2026-11-17 b132: created from the dokimi repository
- 2026-11-18 f-b132: planted-skill-values-adopted dropped as a rival of experience-copying, which is attached here as evidence+ instead (verifier b132, log 18272); statement unchanged
