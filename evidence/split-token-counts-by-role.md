---
name: Count tokens separately for the main agent and each helper
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Track the main agent's non-cached input, cached input, output, reasoning tokens, peak context size and number of rounds, and keep separate token counters for each helper sub-agent's calls, so a run's cost splits by role.

## Sources
- sources/repos/microsoft__SWE-Edit.md: src/sweedit/core/context_manager.py, with editor and viewer counters kept apart from the main agent (unmeasured)

## History
- 2026-11-18 b141: created from the SWE-Edit repo study
