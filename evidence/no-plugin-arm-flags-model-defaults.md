---
name: Flag a rule as a model default with a no-instructions arm
kind: technique
attached_to:
  - {to: scaffolding-expires-with-the-model, as: technique}
---
Run the reference cases also with the instructions unloaded; a rule whose deletion went uncaught is flagged as a model default when every related grader passes every run without it.

## Sources
- notes/items/gh-jameskomo-config-drift-checker.md: modelDefaultGraders; graders are tied to rules by shared words, a heuristic the authors warn about, and the published verdicts rest on one run each

## History
- 2026-11-16 b37: created from config-drift-checker
