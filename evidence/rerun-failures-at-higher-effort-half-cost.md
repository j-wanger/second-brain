---
name: "Low effort with failures rerun at higher effort held the pass rate at about half cost"
kind: finding
attached_to:
  - {to: match-compute-to-difficulty, as: evidence+}
---
Running everything at low effort and re-running only checker-detected failures at higher effort held, or slightly beat, the all-high pass rate for a little over half the cost, counting the failed cheap attempts.

## Sources
- sources/repos/anthropics__skills.md: cost-optimization.md; Anthropic's coding runs; needs a usable failure signal and lengthens wall-clock on failures; second-hand guide figures from Anthropic's runs; models, task counts and trials not stated

## History
- 2026-11-17 b114: created from the anthropics/skills repo study
