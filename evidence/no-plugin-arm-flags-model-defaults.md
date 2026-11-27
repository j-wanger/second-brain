---
name: "One checker flags possible model defaults with a no-instructions arm"
kind: technique
attached_to:
  - {to: scaffolding-expires-with-the-model, as: technique}
---
One checker also runs reference cases with instructions unloaded and flags a rule as a possible model default when every related grader passes every run without it; insensitive tests can give the same result.

## Sources
- notes/items/gh-jameskomo-config-drift-checker.md: modelDefaultGraders; graders are tied to rules by shared words, a heuristic the authors warn about, and the published verdicts rest on one run each

## History
- 2026-11-16 b37: created from config-drift-checker
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/8 (sources/owner/2026-11-27-walkthrough-improving-the-harness-8-retiring-an-aid.md; review/improving-the-harness-8-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
