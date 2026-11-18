---
name: "Prompt cost followed the actions an instruction triggered, not its length"
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
In one measured decomposition, "verify twice" added 48% per-case cost and "be maximally thorough" 39%; one extra tool round added roughly a third, while longer inert prompt text was nearly free when cached.

## Sources
- sources/repos/anthropics__skills.md: cost-hillclimb.md; one decomposition; workload, model and case counts not stated

## History
- 2026-11-17 b114: created from the anthropics/skills repo study
