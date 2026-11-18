---
name: "Admit a recalled memory note only if it recomputes or matches a sealed reference"
kind: technique
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
At recall, admit a memory note only if it recomputes from its own inputs or matches a sealed reference whose digest is checked against an anchor held outside the agent; a digest mismatch rejects the note before any verification runs.

## Sources
- sources/repos/veriker__relyable.md: relyable/memory/gate.py, REFERENCE_ANCHOR_MISMATCH (unmeasured here; results in recall-gate-beat-agent-reverify-on-poisoned-memory)

## History
- 2026-11-18 b162: created from the relyable repo study; a recall-time gate against poisoned memory
