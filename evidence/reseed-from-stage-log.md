---
name: Resume a lost session from a composed seed, not a transcript replay
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Resume a lost agent session with one author-composed seed plus a progress preamble generated from the stage log, not a transcript replay, and tell the agent to read the files rather than assume what earlier stages left.

## Sources
- sources/repos/VirtusLab__orca.md: ADR 0018 and progress-preamble.md; the ADR calls the seed cheap, predictable and free of re-applying past effects (unmeasured)

## History
- 2026-11-17 b108: created from the Orca repo
