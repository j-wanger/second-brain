---
name: "Before compaction, extract durable rules in the user's own words to a reloaded rules folder"
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
  - {to: type-memory-by-distortion-tolerance, as: technique}
---
At pre-compaction and session end, send only new human turns to a model that copies durable rules in the user's own words, never paraphrased, into a rules folder the runtime reloads after compaction; nothing is re-injected per turn.

## Sources
- sources/repos/searchsim-org__knowledge-triage-skill.md: hooks/hooks.json, scripts/triage.py and references/memory.md; unmeasured

## History
- 2026-11-18 b154: created from the knowledge-triage skill repo study
