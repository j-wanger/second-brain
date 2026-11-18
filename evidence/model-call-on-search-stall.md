---
name: "Call a model only when a deterministic search stalls, with backoff"
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Run the deterministic search and call a model only after a stall, such as 25 iterations or 30 seconds without coverage gain. Double the stall limit after each call, and cap stall-triggered calls separately.

## Sources
- notes/items/gh-se2p-pynguin.md: Pynguin llmosalgorithm.py _StallTracker; configuration.py defaults
- notes/items/gh-microsoft-codamosa.md: CodaMosa calls a code model after 25 iterations with no new covered goals, injects its tests as seeds, and doubles the plateau length when no model-derived test survived
- sources/repos/se2p__pynguin.md: repo study, llmosalgorithm.py stall tracker resets after an intervention and doubles the plateau length; stall queries capped apart from seeding queries

## History
- 2026-11-16 b28: created, from Pynguin
- 2026-11-16 b57: Sources line from CodaMosa
- 2026-11-18 b154: Sources line from the Pynguin repo study; statement unchanged
